---
role: audit
status: stable
index: "[Audits of apoikia](docs/_audits/_index.md)"
aliases: [Vocabulary of the meeting system]
tags: []
purpose: "checks the terms of the meeting system against reference frameworks, and fixes the terms adopted"
---

# Vocabulary of the meeting system

## Audit state

This audit assesses the vocabulary of the planning repository: the kinds of entries, the states, the parts of a meeting, the roles, and the fields of the forms and of the GitHub Project. The audit was conducted on 18 November 2026, and its decisions are applied to the forms, the dashboard and the documentation of the template `team-workspace`.

The audit was triggered by the term "Practical point", whose two words depart from the single-term labels of the other kinds of entries.

The [audit of the logistics form](team-meetings-logistics-form.md), conducted the same day, amends two decisions of this audit: the field "Expected outcome" is named "Purpose" and gains the value "Solve", and the logistics entries no longer carry a duration.

## Criteria

A term is retained when it satisfies the criteria below, in decreasing priority:

- **No collision:** the term does not have another meaning in GitHub ("issue", "organization", "project").
- **Discrimination:** the term distinguishes its category from the neighbouring ones.
- **Accessibility:** the term is understood by team members who are neither developers nor native speakers, without knowledge of a framework.
- **Convention:** the term matches the usage of at least one reference framework.
- **Form:** the term is a single word, usable as a label.

## Reference frameworks

The terms of each framework are cited from general knowledge of its primary text. They were not checked against the texts during this audit.

| Framework | Primary text | Relevant vocabulary |
| --- | --- | --- |
| Parliamentary procedure | *Robert's Rules of Order Newly Revised* | Order of business: minutes, reports, unfinished business, new business; announcements; motion; adjournment |
| Committee and board practice | Conventions of minutes and board papers | Agenda item, matters arising, any other business, action item or action point; papers marked "for decision", "for discussion", "for information"; chair, secretary |
| Holacracy | *Holacracy Constitution*, tactical meeting | Check-in round, checklist review, metrics review, project updates, triage of tensions, closing round; next-action, project; facilitator, secretary |
| Sociocracy | Sociocratic circle method; Sociocracy 3.0 | Opening round, administrative part, content part (report, exploration, decision), closing round; proposal; facilitator, secretary |
| Entrepreneurial Operating System | G. Wickman, *Traction*, Level 10 Meeting | Segue, scorecard, rock review, headlines, to-do list, issues list (identify, discuss, solve), conclude |
| Lean Coffee | Lean Coffee format | Topic; columns "to discuss", "discussing", "discussed"; dot voting; timebox |
| Scrum | *The Scrum Guide* | Timebox; Daily Scrum; impediment; backlog item |
| Kanban | Kanban method | Columns "to do", "doing", "done"; work-in-progress limit |
| Getting Things Done | D. Allen, *Getting Things Done* | Inbox, capture, clarify, next action, weekly review |

## Kinds of entries

### Practical or organizational matters

The category gathers the matters that are not scientific content. It is defined by exclusion, whereas the frameworks classify by purpose (announcement, exploration, proposal). Therefore, no single term covers it exactly. Instead, the field "Purpose" of the form carries the classification by outcome.

| Candidate | Origin | Assessment |
| --- | --- | --- |
| Topic | Lean Coffee | Rejected. Every entry is a topic, so the term fails discrimination. |
| Practical point | Prose of the README | Rejected on form: two words. |
| Logistics | Usage of laboratories and conferences | **Adopted.** Transparent across languages, and parallel to an uncountable label. Its literal sense is narrower than the category, which the description of the form compensates. |
| Matter | Committee practice ("matters arising") | Rejected. A presentation is also a matter, so the term fails discrimination. |
| Housekeeping | Meeting idiom | Rejected on accessibility: idiomatic and metaphorical. |
| Issue | Entrepreneurial Operating System | Rejected on collision with GitHub, where every entry is an issue. |
| Tension | Holacracy | Rejected on accessibility: jargon of one framework, with a negative connotation. |
| Organization | — | Rejected on collision with the GitHub organization. |
| Announcement, Question, Proposal | Parliamentary procedure, sociocracy | Rejected. Each covers one purpose only. |

### Other kinds

| Former term | Reference terms | Decision |
| --- | --- | --- |
| News | "GitHub Project updates" (Holacracy), "headlines" (Entrepreneurial Operating System), "reports" (parliamentary procedure) | **Replaced by "Update".** "News" also denotes announcements, and the README defined the kind as an update on recent work. |
| Presentation | "Talk", "journal club" (academic usage) | Kept. |
| Action | "Action item" (minutes), "to-do" (Entrepreneurial Operating System), "next action" (Getting Things Done, Holacracy) | Kept. |

## Other terms

| Former term | Reference terms | Decision |
| --- | --- | --- |
| Entry | "Agenda item" (parliamentary procedure, committee practice), "topic" (Lean Coffee), "issue" (GitHub) | Kept. "Item" is the convention, but updates and actions are not agenda items, and "entry" avoids "issue". |
| Proposed, scheduled, done | "To do, doing, done" (Kanban), "to discuss, discussing, discussed" (Lean Coffee) | Kept. |
| Decide, Consult, Inform | "For decision, for discussion, for information" (board papers); "decision, exploration, report" (sociocracy) | **"Consult" replaced by "Discuss".** The logistics form audit later added "Solve". |
| Timebox | Scrum, Lean Coffee | **Replaced by "Duration"**, on accessibility. |
| Closure | "Closing round" (Holacracy, sociocracy), "conclude" (Entrepreneurial Operating System), "adjournment" (parliamentary procedure) | **Replaced by "Closing".** |
| Session | "Meeting" in every framework | **Replaced by "Meeting".** The two words designated one concept. |
| Inbox | Getting Things Done | **Removed.** The list takes the name of its kind, "Logistics". |
| Organizer | "Chair", "secretary" (the secretary schedules the meetings in Holacracy) | Kept. |
| Facilitator | Holacracy, sociocracy | Kept, restricted to displaying the dashboard and leading the team through the agenda. |
| — | "Timekeeper" (common meeting roles) | **Added.** The timekeeper follows the time allotted to each entry. |
| Scribe | "Secretary", "minute-taker" | Kept, as an optional role. |

## Adopted vocabulary

| Concept | Term |
| --- | --- |
| Kinds of entries | Logistics, Update, Presentation ("Action" was removed by the [decision on tasks](../_decisions/team-meetings-tasks.md)) |
| States of an entry | Proposed, Scheduled, In progress, Done, Cancelled ("In progress" and "Cancelled" were added later) |
| Purposes of a logistics entry | Inform, Discuss, Decide, Solve |
| Parts of a meeting | Follow-up, Logistics, Updates, Presentations, Closing ("Follow-up" replaced "Actions") |
| Roles | Organizer, Facilitator, Timekeeper, Scribe |
| Field of the GitHub Project assigning an entry to a meeting | `Scheduled` (first named `Meeting`) |
| View of the dashboard displayed during a meeting | *Meeting* |
| Time allotted to an entry or to a part | Duration |

The kind is named "Update" in the singular, as "Presentation" and "Action", and the part of a meeting "Updates" in the plural.

## Application

The decisions are applied as follows:

| Location | Change |
| --- | --- |
| `templates/team-workspace/{{ forms_dir }}/` | Forms `logistics.yml` and `update.yml` with their issue types and labels, option "Discuss", question "Duration (minutes)", since removed from the logistics form |
| `templates/team-workspace/team-meetings/config.toml.jinja` | Keys `logistics` and `update` under `[kinds]`, parts "Logistics", "Updates" and "Closing", keys `meeting` and `duration` under `[fields]`, key `meetings_ahead` |
| `src/apoikia/meetingboard/` | Same terms in the program and on the page, view *Meeting* with the shortcut `M` |
| `README.md`, `docs/` | Same terms, role of timekeeper in the process |

The checks passed after the changes: the unit tests, the validation of the query against the published schema of GitHub, and a run of both views in a browser with the sample data.

## Open points

- The README designates the facilitator as "the person who projects the screen". Therefore, the two designations remain to unify.
- The issue types and the GitHub Project are not created yet, so the adopted names apply without migrating existing entries.
