"""Loading and validation of an organization specification (`spec.yml`)."""

from __future__ import annotations

import json
from importlib import resources
from pathlib import Path
from typing import Any

import yaml
from jsonschema import Draft202012Validator

_SCHEMA_NAME = "spec.schema.json"


class SpecError(ValueError):
    """A specification that cannot be applied."""


def schema_path() -> Path:
    """Locate the schema: in the source tree of apoikia, else inside the installed package."""
    source = Path(__file__).resolve().parents[2] / "schemas" / _SCHEMA_NAME
    if source.is_file():
        return source
    packaged = resources.files("apoikia") / "schemas" / _SCHEMA_NAME
    return Path(str(packaged))


def load(path: Path) -> dict[str, Any]:
    """Read a specification, and check it against the schema and the rules it cannot state."""
    try:
        spec = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as error:
        raise SpecError(f"{path}: {error}") from error
    schema = json.loads(schema_path().read_text(encoding="utf-8"))
    errors = sorted(Draft202012Validator(schema).iter_errors(spec), key=lambda e: list(e.path))
    if errors:
        details = "\n".join(f"  {_location(e.path)}: {e.message}" for e in errors)
        raise SpecError(f"{path} does not match the schema:\n{details}")
    _check_teams(spec.get("teams", []))
    return spec


def _location(path) -> str:
    return "/".join(map(str, path)) or "(root)"


def _check_teams(teams: list[dict[str, Any]]) -> None:
    seen: set[str] = set()
    for team in teams:
        slug = slugify(team["name"])
        if slug in seen:
            raise SpecError(f"team {team['name']!r} is declared twice")
        seen.add(slug)
        both = _fold(team.get("maintainers", [])) & _fold(team.get("members", []))
        if both:
            raise SpecError(f"team {team['name']!r}: {sorted(both)} both maintainers and members")


def slugify(name: str) -> str:
    """Return the slug GitHub derives from a team name."""
    slug = "".join(c if c.isalnum() else "-" for c in name.lower())
    return "-".join(part for part in slug.split("-") if part)


def _fold(logins: list[str]) -> set[str]:
    return {login.casefold() for login in logins}
