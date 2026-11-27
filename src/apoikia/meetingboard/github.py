"""Read access to a GitHub organization Project through the GraphQL API.

Nothing here writes to GitHub. The token is resolved on the machine that runs
the server and is never sent to the browser.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import urllib.error
import urllib.request
from collections.abc import Callable
from typing import Any, Protocol

ENDPOINT = "https://api.github.com/graphql"

TokenProvider = Callable[[], str]


class GitHubError(RuntimeError):
    """A failure the person running the dashboard can act on."""


def token_from_environment_or_cli() -> str:
    """Use ``GH_TOKEN``/``GITHUB_TOKEN`` if set, otherwise the session of the GitHub CLI."""
    for name in ("GH_TOKEN", "GITHUB_TOKEN"):
        if token := os.environ.get(name, "").strip():
            return token
    if shutil.which("gh") is None:
        raise GitHubError(
            "No GitHub credentials found. Install the GitHub CLI and run "
            "'gh auth login', or set the GH_TOKEN environment variable."
        )
    result = subprocess.run(
        ["gh", "auth", "token"], capture_output=True, text=True, check=False, timeout=15
    )
    if result.returncode != 0 or not result.stdout.strip():
        raise GitHubError("The GitHub CLI is not signed in. Run 'gh auth login'.")
    return result.stdout.strip()


class Transport(Protocol):
    """Executes one GraphQL operation and returns its ``data`` member."""

    def execute(self, query: str, variables: dict[str, Any]) -> dict[str, Any]: ...


class HttpTransport:
    def __init__(self, token_provider: TokenProvider, endpoint: str = ENDPOINT) -> None:
        self._token_provider = token_provider
        self._endpoint = endpoint

    def execute(self, query: str, variables: dict[str, Any]) -> dict[str, Any]:
        request = urllib.request.Request(
            self._endpoint,
            data=json.dumps({"query": query, "variables": variables}).encode(),
            headers={
                "Authorization": f"Bearer {self._token_provider()}",
                "Content-Type": "application/json",
                "User-Agent": "meetingboard",
            },
        )
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                payload = json.load(response)
        except urllib.error.HTTPError as exc:
            if exc.code == 401:
                raise GitHubError("GitHub rejected the credentials. Run 'gh auth login'.") from exc
            if exc.code == 403:
                raise GitHubError(
                    "GitHub refused the request (HTTP 403). The token may need to be "
                    "authorized for the organization's single sign-on, or a rate limit was hit."
                ) from exc
            raise GitHubError(f"GitHub answered with HTTP {exc.code}.") from exc
        except (urllib.error.URLError, TimeoutError) as exc:
            raise GitHubError(f"GitHub could not be reached: {exc}") from exc
        if errors := payload.get("errors"):
            raise GitHubError(_explain(errors))
        return payload["data"]


def _explain(errors: list[dict[str, Any]]) -> str:
    kinds = {error.get("type") for error in errors}
    if "INSUFFICIENT_SCOPES" in kinds:
        return "The token cannot read Projects. Run 'gh auth refresh -s read:project' and reload."
    if "NOT_FOUND" in kinds:
        return (
            "Organization or project not found. Check 'organization' and "
            "'project_number' in config.toml, and that the account can open the project."
        )
    return "; ".join(str(error.get("message", error)) for error in errors)


_ITERATION = "id title startDate duration"

PROJECT_QUERY = """
query MeetingBoard($org: String!, $number: Int!, $meetingField: String!, $cursor: String) {
  organization(login: $org) {
    projectV2(number: $number) {
      title
      url
      field(name: $meetingField) {
        ... on ProjectV2IterationField {
          configuration {
            iterations { ITERATION_FIELDS }
            completedIterations { ITERATION_FIELDS }
          }
        }
      }
      items(first: 100, after: $cursor) {
        pageInfo { hasNextPage endCursor }
        nodes {
          id
          isArchived
          fieldValues(first: 30) {
            nodes {
              __typename
              ... on ProjectV2ItemFieldSingleSelectValue {
                name
                field { ... on ProjectV2FieldCommon { name } }
              }
              ... on ProjectV2ItemFieldNumberValue {
                number
                field { ... on ProjectV2FieldCommon { name } }
              }
              ... on ProjectV2ItemFieldTextValue {
                text
                field { ... on ProjectV2FieldCommon { name } }
              }
              ... on ProjectV2ItemFieldDateValue {
                date
                field { ... on ProjectV2FieldCommon { name } }
              }
              ... on ProjectV2ItemFieldIterationValue {
                iterationId
                field { ... on ProjectV2FieldCommon { name } }
              }
            }
          }
          content {
            __typename
            ... on DraftIssue {
              title
              body
              updatedAt
              creator { login avatarUrl ... on User { name } }
            }
            ... on Issue {
              number
              title
              url
              state
              stateReason
              body
              updatedAt
              issueType { name }
              author { login avatarUrl ... on User { name } }
              assignees(first: 5) { nodes { login avatarUrl name } }
              labels(first: 10) { nodes { name } }
              comments { totalCount }
            }
          }
        }
      }
    }
  }
}
""".replace("ITERATION_FIELDS", _ITERATION)


def fetch_project(
    transport: Transport, organization: str, number: int, meeting_field: str
) -> dict[str, Any]:
    """Return the project with every page of items merged into ``items``.

    The result keeps GitHub's shape (``title``, ``url``, ``field``) except that
    ``items`` is a plain list of item nodes.
    """
    items: list[dict[str, Any]] = []
    cursor: str | None = None
    project: dict[str, Any] | None = None
    while True:
        data = transport.execute(
            PROJECT_QUERY,
            {
                "org": organization,
                "number": number,
                "meetingField": meeting_field,
                "cursor": cursor,
            },
        )
        project = (data.get("organization") or {}).get("projectV2")
        if project is None:
            raise GitHubError(f"Project {number} was not found in organization '{organization}'.")
        page = project["items"]
        items.extend(node for node in page["nodes"] if node)
        if not page["pageInfo"]["hasNextPage"]:
            break
        cursor = page["pageInfo"]["endCursor"]
    return {
        "title": project["title"],
        "url": project["url"],
        "field": project["field"],
        "items": items,
    }
