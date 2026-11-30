---
role: audit
status: stable
index: "[Audits of apoikia](docs/_audits/_index.md)"
aliases: [Form of the track entries]
tags: []
purpose: "checks the fields of the track form against reference frameworks, and fixes the fields adopted"
---

# Form of the track entries

## Audit state

This audit assesses the fields of the form *Track* of the planning repository, which opens the entry of a research project in the [project tracking](../_decisions/team-timeline-structure.md). The audit was conducted on 25 November 2026, and its decisions are applied to the form and the documentation of the template `team-workspace`. The form was withdrawn on 28 November 2026, when a research project became a repository ([structure of the timeline](../_decisions/team-timeline-structure.md)). The audit is kept as the record of its fields.

The audit applies the criteria of the [audit of the logistics form](team-meetings-logistics-form.md): effort, convention, and no duplication.

## Reference frameworks

The elements of each framework are cited from general knowledge. They were not checked against primary texts during this audit.

| Framework | Fields prescribed for a project |
| --- | --- |
| GitHub Project charter (project management) | Title, purpose, objectives, scope, responsible person, stakeholders, milestones, budget, risks |
| Grant proposal | Title, acronym, abstract, aims, principal investigator, partners, duration, funding |
| Preregistration | Title, authors, research questions, hypotheses, design |
| Laboratory project registry, data management plan | Members, location of the data and of the code, ethics approval |
| Epic (agile planning) | Title, description, owner, while the content lies in the child items |

## Elements across the frameworks

| Element | Charter | Grant | Preregistration | Registry | Epic |
| --- | :-: | :-: | :-: | :-: | :-: |
| Title | ✓ | ✓ | ✓ | ✓ | ✓ |
| Overall intent | ✓ | ✓ | ✓ | | ✓ |
| Members | ✓ | ✓ | ✓ | ✓ | |
| Responsible person | ✓ | ✓ | | | ✓ |
| External partners | ✓ | ✓ | | | |
| Dates or duration | ✓ | ✓ | | | |
| Location of the material | | | | ✓ | |
| Objectives or milestones | ✓ | ✓ | | | ✓ |
| Budget or funding | ✓ | ✓ | | | |

## Adopted fields

| Field | Type | Required | Role |
| --- | --- | :-: | --- |
| Title | Text, provided by GitHub | Yes | Short name by which the team designates the project |
| Nature | Choice of one or several among Experimental, Computational, Theoretical, Methodological, Synthesis | Yes | Kind of work, to classify the projects |
| Aim | Free text | Yes | What the project seeks to establish or to produce, and by which approach |
| Lead | Text | No | Member who answers for the project |
| Collaborators | Text | No | Partners outside the team |
| Resources | Free text | No | Links to the code, the data and the manuscript |
| Keywords | Text | No | Terms that characterize the project |

Outside the form:

| Element | Location | Reason |
| --- | --- | --- |
| Contributors | *Assignees* of the entry | Same convention as the presenter of a presentation, which allows the filter `assignee:@me` |
| Start and end | Fields `Start date` and `Target date` of the GitHub Project | A form cannot fill a date field of a GitHub Project |

### Name of the field "Aim"

| Candidate | Assessment |
| --- | --- |
| Question | Fits a hypothesis-driven project, not a methodological one, which produces a tool rather than an answer |
| Purpose | Already names a field of the form *Logistics*, with another meaning |
| Objective | Designates a result to reach in most planning vocabularies, and would be confused with the entry `Goal` |
| Aim | Overall intent of a project in the vocabulary of grants, valid for any nature of project |

"Aim" is adopted: the aim states the direction of the whole project, and the goals are its dated results.

### Values of the nature

| Value | Content |
| --- | --- |
| Experimental | Collection and analysis of new data, on participants or patients |
| Computational | Modelling or simulation, or model-based analysis of existing data |
| Theoretical | Conceptual or formal development, without data |
| Methodological | Development of a method, a tool or a protocol |
| Synthesis | Review or meta-analysis of published work |

Several values may be selected, since a project often combines two natures.

### Dates

The dates of a track bound the dates admissible for its goals. They are recorded in the same fields as those of the goals, so each track enters the GitHub Project, and a view restricted to the tracks shows every project over its duration. GitHub does not enforce the bounds: a goal dated outside its track is accepted.

### Lead

*Assignees* cannot distinguish one member among the contributors. An optional text field was preferred to the convention that the author of the track is its lead, since a track may be opened by another member.

## Elements excluded

| Element | Reason |
| --- | --- |
| Objectives and milestones | They are the goals, attached as sub-issues |
| Budget and funding | Not treated with all the members, as decided for the meetings |
| Risks, scope, hypotheses, design | They belong to the scientific documents of the project, not to its tracking |
| State | A track is open while the project runs, and closed when it ends |

## Application

| Location | Change |
| --- | --- |
| `templates/team-workspace/{{ forms_dir }}/project-track.yml.jinja` | The adopted fields, in the order nature, aim, keywords, lead, collaborators, resources, and the key `projects` naming the GitHub Project |
| `templates/team-workspace/project-tracking/docs/usage/forms.md` | Section on the form |
| `templates/team-workspace/project-tracking/docs/usage/tracking.md` | Dates of the tracks, view *Tracks* |
| `templates/team-workspace/project-tracking/docs/administration/setup.md` | Routing of the tracks to the GitHub Project, views |

## Open points

- Whether a private repository on the Free plan accepts several assignees per entry remains to verify. If it accepts one only, the contributors need a text field.
- The form is not published, and its rendering on GitHub is not verified, in particular the multiple choice of the nature.
