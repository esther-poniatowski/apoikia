"""Teams (`teams`): existence, description, visibility, and memberships.

Memberships of a team are managed only when the team declares `maintainers` or `members`, even as
empty lists; a team declaring neither keeps its memberships unchanged. Teams and memberships that
the specification does not declare are reported as destructive changes.
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from apoikia.github import GitHubApi, Request
from apoikia.plan import Action, Change
from apoikia.spec import slugify

MAINTAINER = "maintainer"
MEMBER = "member"
_ATTRIBUTES = ("description", "privacy")


class TeamsSection:
    key = "teams"

    def plan(self, spec: Mapping[str, Any], api: GitHubApi) -> list[Change]:
        declared = spec.get(self.key)
        if declared is None:
            return []
        org = spec["org_login"]
        existing = {team["slug"]: team for team in api.get_all(f"orgs/{org}/teams")}
        changes: list[Change] = []
        for team in declared:
            slug = slugify(team["name"])
            current = existing.pop(slug, None)
            if current is None:
                changes.append(self._create(org, slug, team))
                current_roles: dict[str, str] = {}
            else:
                changes.extend(self._update(org, slug, team, current))
                current_roles = _roles(api, org, slug)
            if "maintainers" in team or "members" in team:
                changes.extend(self._memberships(org, slug, _declared_roles(team), current_roles))
        for slug in sorted(existing):
            changes.append(
                Change(
                    section=self.key,
                    action=Action.DELETE,
                    target=slug,
                    detail="team not declared",
                    requests=(Request("DELETE", f"orgs/{org}/teams/{slug}"),),
                    destructive=True,
                )
            )
        return changes

    def _create(self, org: str, slug: str, team: Mapping[str, Any]) -> Change:
        body = {"name": team["name"], **{k: team[k] for k in _ATTRIBUTES if k in team}}
        return Change(
            section=self.key,
            action=Action.CREATE,
            target=slug,
            detail=f"team ({team.get('privacy', 'secret')})",
            requests=(Request("POST", f"orgs/{org}/teams", body),),
        )

    def _update(
        self, org: str, slug: str, team: Mapping[str, Any], current: Mapping[str, Any]
    ) -> list[Change]:
        return [
            Change(
                section=self.key,
                action=Action.UPDATE,
                target=slug,
                detail=f"{attribute}: {current.get(attribute)!r} -> {team[attribute]!r}",
                requests=(
                    Request("PATCH", f"orgs/{org}/teams/{slug}", {attribute: team[attribute]}),
                ),
            )
            for attribute in _ATTRIBUTES
            if attribute in team and current.get(attribute) != team[attribute]
        ]

    def _memberships(
        self, org: str, slug: str, declared: dict[str, str], current: dict[str, str]
    ) -> list[Change]:
        path = f"orgs/{org}/teams/{slug}/memberships"
        changes = []
        for login, role in sorted(declared.items()):
            if current.get(login) != role:
                action = Action.CREATE if login not in current else Action.UPDATE
                changes.append(
                    Change(
                        section=self.key,
                        action=action,
                        target=slug,
                        detail=f"{login} as {role}",
                        requests=(Request("PUT", f"{path}/{login}", {"role": role}),),
                    )
                )
        for login in sorted(set(current) - set(declared)):
            changes.append(
                Change(
                    section=self.key,
                    action=Action.DELETE,
                    target=slug,
                    detail=f"{login} ({current[login]}) not declared",
                    requests=(Request("DELETE", f"{path}/{login}"),),
                    destructive=True,
                )
            )
        return changes


def _declared_roles(team: Mapping[str, Any]) -> dict[str, str]:
    roles = {login.casefold(): MEMBER for login in team.get("members", [])}
    roles.update({login.casefold(): MAINTAINER for login in team.get("maintainers", [])})
    return roles


def _roles(api: GitHubApi, org: str, slug: str) -> dict[str, str]:
    roles = {}
    for role in (MEMBER, MAINTAINER):
        for user in api.get_all(f"orgs/{org}/teams/{slug}/members", {"role": role}):
            roles[user["login"].casefold()] = role
    return roles
