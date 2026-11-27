"""Typed configuration, loaded from a TOML file.

The configuration is the only place where names specific to one GitHub
organization appear (project number, field names, issue-type names). Every
other module depends on these value objects, never on the file format.
"""

from __future__ import annotations

import tomllib
from collections.abc import Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Literal

BlockKind = Literal["overhead", "science"]
BlockSource = Literal["followup", "logistics", "updates", "presentations", "closing"]
ItemKind = Literal["logistics", "update", "presentation"]

WEEKDAYS = ("monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday")


class ConfigError(ValueError):
    """The configuration file is missing a value or holds an invalid one."""


@dataclass(frozen=True, slots=True)
class Block:
    """One segment of the meeting template (for instance "Logistics")."""

    key: str
    label: str
    minutes: int
    kind: BlockKind
    source: BlockSource


@dataclass(frozen=True, slots=True)
class FieldNames:
    """Names of the Project fields. Only ``status`` and ``meeting`` are required
    to exist; the others override values entered in the issue forms."""

    status: str = "Status"
    meeting: str = "Scheduled"
    order: str = "Order"
    purpose: str = "Purpose"
    nature: str = "Nature"


@dataclass(frozen=True, slots=True)
class MeetingTime:
    weekday: str = "thursday"
    time: str = "14:00"

    @property
    def weekday_index(self) -> int:
        return WEEKDAYS.index(self.weekday)


DEFAULT_KINDS: Mapping[ItemKind, tuple[str, ...]] = {
    "logistics": ("Logistics", "logistics"),
    "update": ("Update", "update"),
    "presentation": ("Presentation", "presentation"),
}

DEFAULT_BLOCKS: tuple[Block, ...] = (
    Block("updates", "Updates", 5, "overhead", "updates"),
    Block("followup", "Follow-up", 5, "overhead", "followup"),
    Block("logistics", "Logistics", 10, "overhead", "logistics"),
    Block("science", "Presentations", 35, "science", "presentations"),
    Block("closing", "Closing", 5, "overhead", "closing"),
)


@dataclass(frozen=True, slots=True)
class Config:
    organization: str
    project_number: int
    team_name: str = "Research team"
    cache_seconds: int = 30
    meetings_ahead: int = 4
    meeting: MeetingTime = field(default_factory=MeetingTime)
    fields: FieldNames = field(default_factory=FieldNames)
    kinds: Mapping[ItemKind, tuple[str, ...]] = field(default_factory=lambda: dict(DEFAULT_KINDS))
    blocks: tuple[Block, ...] = DEFAULT_BLOCKS

    def kind_of(self, names: list[str]) -> ItemKind | None:
        """Map issue-type or label names to an area, case-insensitively."""
        lowered = {name.casefold() for name in names}
        for kind, aliases in self.kinds.items():
            if lowered & {alias.casefold() for alias in aliases}:
                return kind
        return None


def _require(table: Mapping[str, Any], key: str, kind: type) -> Any:
    if key not in table:
        raise ConfigError(f"Missing '{key}' in the configuration file.")
    value = table[key]
    if not isinstance(value, kind):
        raise ConfigError(f"'{key}' must be of type {kind.__name__}.")
    return value


def _block(table: Mapping[str, Any]) -> Block:
    block = Block(
        key=_require(table, "key", str),
        label=_require(table, "label", str),
        minutes=_require(table, "minutes", int),
        kind=table.get("kind", "overhead"),
        source=_require(table, "source", str),
    )
    if block.kind not in ("overhead", "science"):
        raise ConfigError(f"Block '{block.key}': kind must be 'overhead' or 'science'.")
    if block.source not in ("followup", "logistics", "updates", "presentations", "closing"):
        raise ConfigError(f"Block '{block.key}': unknown source '{block.source}'.")
    if block.minutes <= 0:
        raise ConfigError(f"Block '{block.key}': minutes must be positive.")
    return block


def parse(data: Mapping[str, Any]) -> Config:
    """Build a :class:`Config` from already-decoded TOML data."""
    meeting = MeetingTime(**data.get("meeting", {}))
    if meeting.weekday not in WEEKDAYS:
        raise ConfigError(f"meeting.weekday must be one of {', '.join(WEEKDAYS)}.")
    kinds = dict(DEFAULT_KINDS)
    for kind, aliases in data.get("kinds", {}).items():
        if kind not in DEFAULT_KINDS:
            raise ConfigError(f"Unknown area '{kind}' under [kinds].")
        kinds[kind] = tuple(aliases)
    blocks = tuple(_block(b) for b in data["blocks"]) if "blocks" in data else DEFAULT_BLOCKS
    return Config(
        organization=_require(data, "organization", str),
        project_number=_require(data, "project_number", int),
        team_name=data.get("team_name", "Research team"),
        cache_seconds=data.get("cache_seconds", 30),
        meetings_ahead=data.get("meetings_ahead", 4),
        meeting=meeting,
        fields=FieldNames(**data.get("fields", {})),
        kinds=kinds,
        blocks=blocks,
    )


def load(path: Path) -> Config:
    try:
        with path.open("rb") as handle:
            return parse(tomllib.load(handle))
    except FileNotFoundError as exc:
        raise ConfigError(f"Configuration file not found: {path}") from exc
    except (tomllib.TOMLDecodeError, TypeError) as exc:
        raise ConfigError(f"Invalid configuration in {path}: {exc}") from exc
