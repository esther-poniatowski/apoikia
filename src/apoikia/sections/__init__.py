"""Sections of a specification that apoikia applies through the GitHub REST API.

Each section compares one key of the specification with the organization, and returns the
changes reconciling them. A section reads the organization but never writes to it: writes are
the requests carried by its changes, executed by `apoikia.plan.execute`.
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Protocol

from apoikia.github import GitHubApi
from apoikia.plan import Change
from apoikia.sections.settings import SettingsSection
from apoikia.sections.teams import TeamsSection


class Section(Protocol):
    key: str

    def plan(self, spec: Mapping[str, Any], api: GitHubApi) -> list[Change]:
        """Return the changes reconciling the organization with `spec[self.key]`."""


SECTIONS: tuple[Section, ...] = (SettingsSection(), TeamsSection())

__all__ = ["SECTIONS", "Section"]
