---
role: audit
status: stable
index: "[Audits of apoikia](docs/_audits/_index.md)"
aliases: [Form of the update entries]
tags: []
purpose: "checks the fields of the update form against reference frameworks, and fixes the fields adopted"
---

# Form of the update entries

## Audit state

This audit assesses the fields of the form *Update* of the planning repository. The audit was conducted on 18 November 2026, and its decisions are applied to the form, the dashboard and the documentation of the template `team-workspace`.

The audit applies the criteria of the [audit of the logistics form](team-meetings-logistics-form.md): effort, convention, and no duplication.

## Reference frameworks

The elements of each framework are cited from general knowledge. They were not checked against primary texts during this audit.

| Framework | Structure prescribed for an update |
| --- | --- |
| Scrum, daily meeting | Three questions: what was done, what comes next, what impedes progress |
| Progress, Plans, Problems (PPP) | Three sections of a few lines each, written weekly |
| Holacracy, tactical meeting | GitHub Project updates limited to what has changed since the last meeting, without discussion |
| Entrepreneurial Operating System | Headlines: one sentence of news each, good or bad |
| Status reports with indicators | A colour per project (red, amber, green) and figures |
| Weeknotes | Free narrative of the week |

## Elements across the frameworks

| Element | Scrum | PPP | Holacracy | EOS | Status reports |
| --- | :-: | :-: | :-: | :-: | :-: |
| What changed or was achieved | ✓ | ✓ | ✓ | ✓ | ✓ |
| What comes next | ✓ | ✓ | | | |
| Obstacle | ✓ | ✓ | | ✓ | ✓ |
| One-line headline | | | | ✓ | |
| No discussion during the round | | | ✓ | ✓ | |
| Indicator or figure | | | | | ✓ |

Every framework keeps the update short, and those that structure it isolate the obstacle from the rest.

## Assessment of the former form

The former form followed the pattern of Scrum, with four text areas: "Done", "Next", "Blocked" and "Help wanted", and a preset title "Update from".

| Former element | Assessment |
| --- | --- |
| Done, Next, Blocked, Help wanted | Merged into "Description". Four text areas were excessive for a text read in a few seconds. |
| Blocked, as a text area | Replaced by a checkbox, "Obstacle", which lets the dashboard highlight the update while the difficulty itself is stated in the description. |
| Preset title | Removed. The title states the news as a headline, since GitHub records the author. |
| — | "Nature" added, to distinguish the kinds of news of the initial brief. |

## Adopted fields

| Field | Type | Required | Role |
| --- | --- | :-: | --- |
| Title | Text, provided by GitHub | Yes | The news in one line |
| Nature | Choice among Progress, Dissemination, Recognition, Event, Collaboration | Yes | Kind of news |
| Description | Free text | Yes | What was achieved, the next step, and the obstacle met, if any |
| Obstacle | Checkbox | No | Ticked when an obstacle arises |
| Links | Free text | No | Result or announcement that the update reports |

### Values of the nature

| Value | Content | Origin |
| --- | --- | --- |
| Progress | Advance or result in ongoing work | — |
| Dissemination | Work made public: article submitted or published, talk or poster given, thesis defended | Replaces "Milestone" |
| Recognition | Distinction received from the community: funding, award, invitation | Replaces "Milestone" |
| Event | Conference, workshop, school or seminar attended | Replaces "Activity" |
| Collaboration | Collaboration started, visit or exchange with another team | Replaces "Activity" |

Two candidates were rejected. "Milestone" was too vague: it could designate a significant progress, whereas its examples concerned dissemination or recognition by the community. "Activity" mixed the events attended and the collaborations, whose roles differ.

### Obstacle

A separate text area for the obstacle was first proposed, since every structured framework isolates it. A checkbox was preferred: the member writes one text, and the box carries the only information that the dashboard needs, namely whether to highlight the update. A value "Obstacle" of the nature was also considered, and rejected: it would force two entries to report both a progress and a difficulty.

## Elements excluded

| Element | Reason |
| --- | --- |
| Next step, help wanted, as separate fields | Merged into the description |
| Indicators and colours | Suited to project management, not to research updates |
| Keywords, follow-up | An update is read once, and not searched afterwards |
| Field `Scheduled` | An update is shown at the next meeting, then closed. Therefore, the organizer does not assign it |

## Application

| Location | Change |
| --- | --- |
| `templates/team-workspace/{{ forms_dir }}/meeting-update.yml.jinja` | The adopted fields, in the order nature, description, obstacle, links |
| `src/apoikia/meetingboard/` | Each update shows its title, its nature and its description. In addition, an update whose box is ticked is highlighted and shown first |
| `templates/team-workspace/team-meetings/docs/usage/forms.md` | Section on the form |

The checks passed after the changes: the unit tests, and a run of both views in a browser with the sample data.

## Open points

- "Dissemination" and "Recognition" may be merged if the distinction proves too fine at use.
- The text that GitHub writes in an entry for a ticked box (`- [X]`) is assumed by the dashboard. However, it remains to verify on the first update.
