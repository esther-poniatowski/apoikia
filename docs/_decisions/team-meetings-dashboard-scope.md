---
role: decision
status: stable
index: "[Decisions on apoikia](docs/_decisions/_index.md)"
aliases: [Scope of the meeting dashboard]
tags: []
purpose: "chooses what the dashboard of the meetings displays, given the views that a GitHub Project offers"
id: apoikia-team-meetings-dashboard-scope
---

# Scope of the meeting dashboard

**Status**: Decided on 26 November 2026, after a comparison of the versions from snapshots built with the sample data.

## Problem

The dashboard of the meetings was designed before the GitHub Project had views. It held a view *Board*, showing the upcoming meetings and the open entries, and a view *Meeting*, showing one meeting step by step with a timer. The GitHub Project now has views of its own, and the dashboard has a cost: an installation on the computer of the facilitator, code maintained by one person, and a dependence on the labels of the forms.

## Criteria

- **No duplication:** an information is shown by one tool.
- **Allotted time:** the duration of each part is displayed and counted down, since the meeting system reserves the time of the presentations.
- **Display for the meeting:** a display designed for projection is expected, rather than structured tables.
- **Cost:** installation and maintenance stay proportionate to the use.

## Options

| Option | Content |
| --- | --- |
| A. Native only | The facilitator projects a view of the GitHub Project, while the timekeeper uses a separate timer |
| B. Dashboard unchanged | Views *Board* and *Meeting* |
| C. Dashboard of the current meeting | The dashboard displays and times the upcoming meeting only, whereas the preparation takes place in the GitHub Project |

## Assessment

| Function | Views of the GitHub Project | Dashboard |
| --- | :-: | :-: |
| Entries of each upcoming meeting | Yes | Duplicate |
| Entries left in progress | Yes | Yes, as first part of the meeting |
| Answers of the forms shown at a glance | No: they are text of the entry, not fields | Yes |
| Update reporting an obstacle highlighted | No | Yes |
| Parts of the meeting in order | Partial | Yes |
| Duration per part, countdown, time summary | No | Yes |
| Step-by-step display in full screen | No | Yes |

| Criterion | A | B | C |
| --- | :-: | :-: | :-: |
| No duplication | Yes | No | Yes |
| Allotted time | No | Yes | Yes |
| Display for the meeting | No | Yes | Yes |
| Cost | None | Highest | Reduced |

The view *Board* of the dashboard crosses the meetings, which is the role of the views of the GitHub Project. The view *Meeting* does what the GitHub Project cannot do.

## Outcome

Option D is adopted: the dashboard keeps the view of the upcoming meetings, and is revised.

- **Views:** *By week*, first named *Board* (upcoming meetings, each with its parts and their entries), *Open*, first named *Backlog* (open entries in three columns by kind, formerly below the meetings), *Meeting* (one meeting, block by block). The first two carry the names of the views of the GitHub Project that show the same entries.
- **Time:** a single cursor is moved through a list of the blocks, independently of the block displayed. The elapsed time of the meeting, the share of non-scientific time, the large countdown and the time summary of the closing are removed, since the team found them too insistent. Instead, the time left in the current block is shown on request.
- **Order of the parts:** updates, follow-up, logistics, presentations, closing.
- **Closing:** the entries assigned to the next meeting, without instruction.

Option C had been recommended: the dashboard would display one meeting, the first whose day is not past, without selector of view or of meeting, and the view *Board*, the key `meetings_ahead` of the configuration and the shortcuts `B` and `M` would be removed.

## Consequences of option C, not applied

| Location | Change |
| --- | --- |
| `src/apoikia/meetingboard/page.html` | View *Board*, selector of views and selector of meetings removed |
| `src/apoikia/meetingboard/model.py`, `config.py`, `templates/team-workspace/team-meetings/config.toml.jinja` | One meeting kept, key `meetings_ahead` removed |
| `tests/test_meetingboard.py` | Tests of the single meeting, and of an iteration ending on the day of the meeting |
| `templates/team-workspace/team-meetings/docs/usage/dashboard.md.jinja`, `docs/administration/dashboard-reference.md.jinja` | Section "Display", with the shortcuts and the key removed |

## Reassessment

A team examines, at the review of its meeting process, whether the countdown and the time summary are used. If they are not, option A is considered, and the dashboard retired. The dashboard has not yet been run against the real GitHub Project.
