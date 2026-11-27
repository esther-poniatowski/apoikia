"""Changes computed by comparing a specification with the state of an organization."""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from enum import Enum

from apoikia.github import GitHubApi, Request


class Action(Enum):
    CREATE = "+"
    UPDATE = "~"
    DELETE = "-"


@dataclass(frozen=True)
class Change:
    """One difference between the specification and the organization.

    A destructive change removes something that the specification does not declare. It is
    reported by every plan, and applied only when pruning is requested.
    """

    section: str
    action: Action
    target: str
    detail: str
    requests: tuple[Request, ...]
    destructive: bool = False

    def render(self) -> str:
        line = f"  {self.action.value} {self.target}: {self.detail}"
        return f"{line}  [prune]" if self.destructive else line


@dataclass(frozen=True)
class Plan:
    changes: tuple[Change, ...]

    def __bool__(self) -> bool:
        return bool(self.changes)

    def executable(self, prune: bool) -> tuple[Change, ...]:
        return tuple(c for c in self.changes if prune or not c.destructive)

    def render(self) -> str:
        if not self.changes:
            return "The organization matches the specification."
        lines: list[str] = []
        section = None
        for change in self.changes:
            if change.section != section:
                section = change.section
                lines.append(section)
            lines.append(change.render())
        destructive = sum(c.destructive for c in self.changes)
        summary = f"{len(self.changes)} change(s)"
        if destructive:
            summary += f", of which {destructive} applied only with --prune"
        lines.append(summary)
        return "\n".join(lines)


def execute(changes: Iterable[Change], api: GitHubApi) -> int:
    """Send the requests of each change in order, and return the number of changes applied."""
    count = 0
    for change in changes:
        for request in change.requests:
            api.send(request)
        count += 1
    return count


def combine(changes: Sequence[Sequence[Change]]) -> Plan:
    return Plan(tuple(change for group in changes for change in group))
