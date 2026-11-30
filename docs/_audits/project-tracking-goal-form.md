---
role: audit
status: stable
index: "[Audits of apoikia](docs/_audits/_index.md)"
aliases: [Form of the goal entries]
tags: []
purpose: "checks the fields of the goal form against reference frameworks, and fixes the fields adopted"
---

# Form of the goal entries

## Audit state

This audit assesses the fields of the form *Goal* of the planning repository, which posts a result aimed at by a research project in the [project tracking](../_decisions/team-timeline-structure.md). The audit was conducted on 25 November 2026. Since its fields were adopted without a prior selection by the person responsible, they remain open to revision. Since 28 November 2026, the form is published as a form of the organization, and a goal is posted in the repository of its research project. Therefore, the track of a goal is that repository, and no longer a parent issue.

The audit applies the criteria of the [audit of the logistics form](team-meetings-logistics-form.md): effort, convention, and no duplication. Effort weighs more here than for a [track](project-tracking-track-form.md): a project has many goals, each to post in a few seconds.

## Reference frameworks

The elements of each framework are cited from general knowledge. They were not checked against primary texts during this audit.

| Framework | Structure prescribed for a goal |
| --- | --- |
| SMART criteria | A goal is specific, measurable, achievable, relevant and bounded in time |
| Objectives and key results | An objective, with measurable results that show it is reached |
| Milestone of a project plan | Name, date, deliverable, acceptance criterion |
| Deliverables and milestones of a grant | Title, kind of deliverable, due date, means of verification, responsible partner |
| User story (agile planning) | Statement, and a definition of "done" |

## Elements across the frameworks

| Element | SMART | Key results | Milestone | Grant | User story |
| --- | :-: | :-: | :-: | :-: | :-: |
| Statement of the result | ✓ | ✓ | ✓ | ✓ | ✓ |
| Criterion of completion | ✓ | ✓ | ✓ | ✓ | ✓ |
| Date | ✓ | ✓ | ✓ | ✓ | |
| Kind of result | | | ✓ | ✓ | |
| Person in charge | | | | ✓ | |
| Dependency on another item | | | ✓ | | |

Every framework states the result and what shows it is reached. In addition, the frameworks that plan over time add a date.

## Adopted fields

| Field | Type | Required | Role |
| --- | --- | :-: | --- |
| Title | Text, provided by GitHub | Yes | The result to reach, starting with a verb: "Complete the data collection" |
| Nature | Choice among Preparation, Data, Analysis, Dissemination, Resource | Yes | Kind of result |
| Description | Free text | No | Result expected and criterion of completion, when the title does not suffice |
| Links | Free text | No | Production or other evidence that the goal is reached |

Outside the form:

| Element | Location | Reason |
| --- | --- | --- |
| Track | Parent issue of the goal | Set by creating the goal from the page of its track |
| Dates | Fields `Start date` and `Target date` of the GitHub Project | A form cannot fill a date field of a GitHub Project |
| Members in charge | *Assignees* of the entry | Same convention as for the other entries |

### Values of the nature

| Value | Content |
| --- | --- |
| Preparation | Design protocol, obtain ethics approval or funding, preregister study |
| Data | Collect or acquire data |
| Analysis | Complete analysis, or establish result |
| Dissemination | Submit or publish article, give talk or poster, defend thesis |
| Resource | Release tool, dataset or protocol |

"Dissemination" keeps the meaning that it has in the form *Update*. A single value is selected, since a goal states one result.

### Description

The statement and the criterion of completion are merged into one optional field. Indeed, a title such as "Submit the article" carries both. Therefore, a separate required criterion would add effort to most goals without adding information.

## Elements excluded

| Element | Reason |
| --- | --- |
| Dates | Fields of the GitHub Project |
| Reference to the track, as a text field | A text does not create the relation of sub-issue to parent |
| Dependency | GitHub records it as a relation between entries, outside the form |
| Measurable indicator | Suited to management objectives, whereas a research result is either reached or not |
| Keywords | Carried by the track |

## Application

| Location | Change |
| --- | --- |
| `templates/team-workspace/{{ forms_dir }}/project-goal.yml.jinja` | The adopted fields, and the key `projects` naming the GitHub Project |
| `templates/team-workspace/project-tracking/docs/usage/forms.md.jinja` | Section on the form |

## Open points

- The nature is a text of the entry, not a field of the Project: the views of the GitHub Project cannot filter or group by it. The same holds for the nature of a track. A single-select field of the GitHub Project, set by hand, would be needed for that use.
- The form is not published, and its rendering on GitHub is not verified.
- Whether the creation of a sub-issue from the page of a track offers the choice of the form remains to verify.
