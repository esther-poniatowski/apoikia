"""Access to the GitHub REST API.

The sections of a plan depend on the protocol `GitHubApi`, never on a transport. The transport
`GhCli` delegates authentication to the GitHub CLI (`gh`), so that no token is handled here.
"""

from __future__ import annotations

import json
import subprocess
from collections.abc import Mapping
from dataclasses import dataclass, field
from typing import Any, Protocol

PAGE_SIZE = 100


@dataclass(frozen=True)
class Request:
    """A write operation on the GitHub REST API."""

    method: str
    path: str
    body: Mapping[str, Any] = field(default_factory=dict)

    def __str__(self) -> str:
        return f"{self.method} {self.path}"


class GitHubApiError(RuntimeError):
    """A request rejected by the GitHub REST API or by its transport."""


class GitHubApi(Protocol):
    def get(self, path: str, params: Mapping[str, Any] | None = None) -> Any:
        """Return the decoded response of a GET request."""

    def get_all(self, path: str, params: Mapping[str, Any] | None = None) -> list[Any]:
        """Return every item of a paginated GET request."""

    def send(self, request: Request) -> Any:
        """Execute a write request and return its decoded response."""


class GhCli:
    """Transport running `gh api`, authenticated as the user logged in to the GitHub CLI."""

    def __init__(self, executable: str = "gh") -> None:
        self._executable = executable

    def get(self, path: str, params: Mapping[str, Any] | None = None) -> Any:
        return self._run(["--method", "GET", _with_query(path, params)])

    def get_all(self, path: str, params: Mapping[str, Any] | None = None) -> list[Any]:
        items: list[Any] = []
        page = 1
        while True:
            batch = self.get(path, {**(params or {}), "per_page": PAGE_SIZE, "page": page})
            items.extend(batch)
            if len(batch) < PAGE_SIZE:
                return items
            page += 1

    def send(self, request: Request) -> Any:
        return self._run(
            ["--method", request.method, request.path, "--input", "-"],
            stdin=json.dumps(dict(request.body)),
        )

    def _run(self, arguments: list[str], stdin: str | None = None) -> Any:
        try:
            result = subprocess.run(
                [self._executable, "api", *arguments],
                input=stdin,
                capture_output=True,
                text=True,
                check=False,
            )
        except FileNotFoundError as error:
            raise GitHubApiError("the GitHub CLI (gh) is not installed") from error
        if result.returncode != 0:
            raise GitHubApiError(result.stderr.strip() or result.stdout.strip())
        return json.loads(result.stdout) if result.stdout.strip() else None


def _with_query(path: str, params: Mapping[str, Any] | None) -> str:
    if not params:
        return path
    query = "&".join(f"{key}={value}" for key, value in params.items())
    return f"{path}{'&' if '?' in path else '?'}{query}"
