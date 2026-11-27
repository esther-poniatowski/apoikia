"""In-memory organization implementing `GitHubApi`, for tests."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from apoikia.github import GitHubApiError, Request
from apoikia.spec import slugify


class FakeOrganization:
    def __init__(self, login: str, settings: Mapping[str, Any], creator: str = "creator") -> None:
        self.login = login
        self.settings = dict(settings)
        self.teams: dict[str, dict[str, Any]] = {}
        self.roles: dict[str, dict[str, str]] = {}
        self.creator = creator
        self.sent: list[Request] = []

    def add_team(
        self, name: str, roles: Mapping[str, str] | None = None, **attributes: Any
    ) -> None:
        slug = slugify(name)
        self.teams[slug] = {"name": name, "slug": slug, "privacy": "secret", **attributes}
        self.roles[slug] = dict(roles or {})

    def get(self, path: str, params: Mapping[str, Any] | None = None) -> Any:
        parts = path.split("/")
        if parts == ["orgs", self.login]:
            return dict(self.settings)
        raise GitHubApiError(f"unexpected GET {path}")

    def get_all(self, path: str, params: Mapping[str, Any] | None = None) -> list[Any]:
        parts = path.split("/")
        if parts == ["orgs", self.login, "teams"]:
            return [dict(team) for team in self.teams.values()]
        if len(parts) == 5 and parts[4] == "members":
            role = (params or {}).get("role", "all")
            return [
                {"login": login}
                for login, current in self.roles[parts[3]].items()
                if role in ("all", current)
            ]
        raise GitHubApiError(f"unexpected GET {path}")

    def send(self, request: Request) -> Any:
        self.sent.append(request)
        parts = request.path.split("/")
        body = dict(request.body)
        if request.method == "PATCH" and parts == ["orgs", self.login]:
            self.settings.update(body)
        elif request.method == "POST" and parts == ["orgs", self.login, "teams"]:
            self.add_team(body.pop("name"), {self.creator: "maintainer"}, **body)
        elif request.method == "PATCH" and len(parts) == 4:
            self.teams[parts[3]].update(body)
        elif request.method == "DELETE" and len(parts) == 4:
            del self.teams[parts[3]], self.roles[parts[3]]
        elif request.method == "PUT" and parts[4] == "memberships":
            self.roles[parts[3]][parts[5]] = body["role"]
        elif request.method == "DELETE" and parts[4] == "memberships":
            del self.roles[parts[3]][parts[5]]
        else:
            raise GitHubApiError(f"unexpected {request}")
        return None
