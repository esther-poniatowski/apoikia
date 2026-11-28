"""Domain model of the meeting board and its construction from project data.

``build_board`` is a pure function: (project data, configuration, today) ->
:class:`Board`. It performs no I/O, which keeps it testable against recorded
project data and independent of how that data was obtained.
"""

from __future__ import annotations

import re
from collections.abc import Mapping
from dataclasses import asdict, dataclass, field
from datetime import UTC, date, datetime, timedelta
from typing import Any

from .config import Config, ItemKind

# Reason of closing that GitHub records for an entry withdrawn without being treated.
NOT_PLANNED = "NOT_PLANNED"

_HEADING = re.compile(r"^###\s+(.+?)\s*$", re.MULTILINE)
_EMPTY_ANSWERS = {"", "_no response_", "none", "no", "n/a", "na", "-", "nothing"}
_CHECKED = re.compile(r"^\s*[-*] \[[xX]\]", re.MULTILINE)  # a ticked checkbox of a form
_FOLLOWS = re.compile(r"(?im)^\s*(?:[-*]\s*)?follow-up of\s*:\s*(.+)$")
_URL = re.compile(r"https?://[^\s<>()\[\]\"']+")


@dataclass(frozen=True, slots=True)
class Person:
    login: str
    name: str
    avatar: str | None = None


@dataclass(frozen=True, slots=True)
class Item:
    id: str
    kind: ItemKind
    title: str
    status: str
    open: bool
    number: int | None = None
    url: str | None = None
    meeting_id: str | None = None
    order: float | None = None
    purpose: str | None = None
    addressees: str | None = None
    deadline: str | None = None
    nature: str | None = None
    keywords: str | None = None
    follows: str | None = None
    blocked: bool = False
    comments: int = 0
    material: str | None = None
    updated_at: str | None = None
    owners: tuple[Person, ...] = ()
    sections: Mapping[str, str] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class Meeting:
    id: str
    title: str
    date: str
    is_current: bool


@dataclass(frozen=True, slots=True)
class Board:
    title: str
    project: Mapping[str, str]
    today: str
    generated_at: str
    meeting: Mapping[str, str]
    blocks: tuple[Mapping[str, Any], ...]
    meetings: tuple[Meeting, ...]
    items: tuple[Item, ...]
    demo: bool = False

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


# --- issue-form bodies -------------------------------------------------------


def section_key(heading: str) -> str:
    """``"Follow-up"`` -> ``"follow_up"``."""
    return re.sub(r"[^a-z0-9]+", "_", heading.casefold()).strip("_")


def parse_sections(body: str | None) -> dict[str, str]:
    """Split the Markdown produced by an issue form into its answers.

    Issue forms render each field as a ``### Label`` heading followed by the
    answer. Unanswered optional fields contain ``_No response_`` and are
    dropped.
    """
    if not body:
        return {}
    parts = _HEADING.split(body.replace("\r\n", "\n"))
    sections: dict[str, str] = {}
    for heading, answer in zip(parts[1::2], parts[2::2], strict=True):
        text = answer.strip()
        if text.casefold() not in _EMPTY_ANSWERS:
            sections[section_key(heading)] = text
    return sections


def _first_int(text: str | None) -> int | None:
    match = re.search(r"\d+", text or "")
    return int(match.group()) if match else None


def _choice(text: str | None) -> str | None:
    """``"Decide: a decision is taken"`` -> ``"Decide"`` (an option carries its own explanation)."""
    return (text or "").split(":")[0].strip() or None


def _iso_date(text: Any) -> str | None:
    try:
        return date.fromisoformat(str(text).strip()[:10]).isoformat()
    except ValueError:
        return None


def _follows(links: str | None) -> str | None:
    """``"- Follow-up of: #12"`` in the field "Links" -> ``"#12"``."""
    match = _FOLLOWS.search(links or "")
    return match.group(1).strip() if match else None


def _first_url(text: str | None) -> str | None:
    match = _URL.search(text or "")
    return match.group().rstrip(".,;") if match else None


# --- project data ------------------------------------------------------------


def _field_values(node: Mapping[str, Any]) -> dict[str, Any]:
    """Flatten an item's field values into ``{field name: value}``."""
    values: dict[str, Any] = {}
    for value in (node.get("fieldValues") or {}).get("nodes") or []:
        name = ((value or {}).get("field") or {}).get("name")
        if not name:
            continue
        for key in ("name", "number", "text", "date", "iterationId"):
            if key in value:
                values[name] = value[key]
                break
    return values


def _person(actor: Mapping[str, Any] | None) -> Person | None:
    if not actor or not actor.get("login"):
        return None
    return Person(actor["login"], actor.get("name") or actor["login"], actor.get("avatarUrl"))


def _author(content: Mapping[str, Any]) -> Person | None:
    return _person(content.get("author") or content.get("creator"))


def _assignees(content: Mapping[str, Any]) -> tuple[Person, ...]:
    nodes = (content.get("assignees") or {}).get("nodes") or []
    return tuple(person for node in nodes if (person := _person(node)))


def _owners(content: Mapping[str, Any]) -> tuple[Person, ...]:
    assignees = [_person(a) for a in (content.get("assignees") or {}).get("nodes") or []]
    people = [p for p in assignees if p]
    if not people:
        author = _person(content.get("author") or content.get("creator"))
        people = [author] if author else []
    return tuple(people)


def _item(node: Mapping[str, Any], config: Config, earlier: frozenset[str]) -> Item | None:
    content = node.get("content") or {}
    if node.get("isArchived") or not content.get("title"):
        return None
    is_draft = content.get("__typename") == "DraftIssue"
    names = [(content.get("issueType") or {}).get("name") or ""]
    names += [label["name"] for label in (content.get("labels") or {}).get("nodes") or []]
    # A draft is the fastest way to capture a logistics entry, so it takes that kind.
    kind = config.kind_of(names) or ("logistics" if is_draft else None)
    if kind is None:
        return None

    values = _field_values(node)
    names_of = config.fields
    sections = parse_sections(content.get("body"))

    is_open = is_draft or content.get("state") == "OPEN"
    meeting_id = values.get(names_of.meeting)
    # The state is derived from two facts: the closing of the entry and its meeting.
    if not is_open:
        status = "Cancelled" if content.get("stateReason") == NOT_PLANNED else "Done"
    elif not meeting_id:
        status = "Proposed"
    else:
        # An entry still open after its meeting is in progress until it is closed.
        status = "In progress" if meeting_id in earlier else "Scheduled"

    order = values.get(names_of.order)

    if kind == "logistics":
        # The assignees of a logistics entry are its addressees; none means the whole team.
        author = _author(content)
        owners = (author,) if author else ()
        addressees = ", ".join(person.name for person in _assignees(content)) or None
    else:
        owners, addressees = _owners(content), None

    return Item(
        id=node["id"],
        kind=kind,
        title=content["title"].strip(),
        status=status,
        open=is_open,
        number=content.get("number"),
        url=content.get("url"),
        meeting_id=meeting_id,
        order=float(order) if isinstance(order, (int, float)) else None,
        purpose=_choice(values.get(names_of.purpose) or sections.get("purpose")),
        addressees=addressees,
        # The deadline is a field of the Project; older entries stated it in their form.
        deadline=_iso_date(values.get(names_of.deadline) or sections.get("deadline")),
        nature=values.get(names_of.nature) or sections.get("nature"),
        keywords=sections.get("keywords"),
        follows=_follows(sections.get("links")) or sections.get("follow_up"),
        blocked=bool(_CHECKED.search(sections.get("obstacle", ""))),
        comments=(content.get("comments") or {}).get("totalCount", 0),
        # The field "Links" holds the resources; older entries kept them in the description.
        material=(
            _first_url(sections.get("links")) or _first_url(sections.get("description"))
            if kind == "presentation"
            else None
        ),
        updated_at=content.get("updatedAt"),
        owners=owners,
        sections=sections,
    )


def _meeting_date(start: date, duration_days: int, weekday_index: int) -> date:
    """The day of the iteration that falls on the meeting weekday."""
    offset = (weekday_index - start.weekday()) % 7
    return start + timedelta(days=offset if offset < max(duration_days, 1) else 0)


def _dated_iterations(
    project: Mapping[str, Any], config: Config
) -> list[tuple[date, Mapping[str, Any]]]:
    """Every iteration of the meeting field with the day of its meeting, in order."""
    configuration = (project.get("field") or {}).get("configuration") or {}
    iterations = [
        *(configuration.get("completedIterations") or []),
        *(configuration.get("iterations") or []),
    ]
    return sorted(
        (
            (
                _meeting_date(
                    date.fromisoformat(it["startDate"]),
                    it["duration"],
                    config.meeting.weekday_index,
                ),
                it,
            )
            for it in iterations
        ),
        key=lambda pair: pair[0],
    )


def _meetings(project: Mapping[str, Any], config: Config, today: date) -> tuple[Meeting, ...]:
    dated = _dated_iterations(project, config)
    upcoming = [(day, it) for day, it in dated if day >= today][: config.meetings_ahead]
    return tuple(
        Meeting(id=it["id"], title=it["title"], date=day.isoformat(), is_current=index == 0)
        for index, (day, it) in enumerate(upcoming)
    )


def build_board(
    project: Mapping[str, Any],
    config: Config,
    today: date,
    *,
    now: datetime | None = None,
    demo: bool = False,
) -> Board:
    earlier = frozenset(it["id"] for day, it in _dated_iterations(project, config) if day < today)
    items = [item for node in project["items"] if (item := _item(node, config, earlier))]
    # Stable sort: an explicit Order value wins, the project's own order breaks ties.
    items.sort(key=lambda item: (item.order is None, item.order or 0.0))
    return Board(
        title=config.title,
        project={"title": project["title"], "url": project["url"]},
        today=today.isoformat(),
        generated_at=(now or datetime.now(UTC)).isoformat(timespec="seconds"),
        meeting={"weekday": config.meeting.weekday, "time": config.meeting.time},
        blocks=tuple(asdict(block) for block in config.blocks),
        meetings=_meetings(project, config, today),
        items=tuple(items),
        demo=demo,
    )
