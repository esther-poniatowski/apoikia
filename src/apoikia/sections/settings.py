"""Organization settings (`settings`): base permission and member privileges."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from apoikia.github import GitHubApi, Request
from apoikia.plan import Action, Change


class SettingsSection:
    """Only the keys present in the specification are managed; the others are left unchanged."""

    key = "settings"

    def plan(self, spec: Mapping[str, Any], api: GitHubApi) -> list[Change]:
        declared: Mapping[str, Any] = spec.get(self.key) or {}
        if not declared:
            return []
        org = spec["org_login"]
        current = api.get(f"orgs/{org}")
        changes = []
        for name, value in declared.items():
            if current.get(name) != value:
                changes.append(
                    Change(
                        section=self.key,
                        action=Action.UPDATE,
                        target=name,
                        detail=f"{_show(current.get(name))} -> {_show(value)}",
                        requests=(Request("PATCH", f"orgs/{org}", {name: value}),),
                    )
                )
        return changes


def _show(value: Any) -> str:
    if isinstance(value, bool):
        return str(value).lower()
    return "(unset)" if value is None else str(value)
