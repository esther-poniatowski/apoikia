---
role: audit
status: stable
index: "[Audits of apoikia](docs/_audits/_index.md)"
aliases: [Form of the logistics entries]
tags: []
purpose: "checks the fields of the logistics form against reference frameworks, and fixes the fields adopted"
---

# Form of the logistics entries

## Audit state

This audit assesses the fields of the form *Logistics* of the planning repository. The audit was conducted on 18 November 2026, and its decisions are applied to the form, the dashboard and the documentation of the template `team-workspace`. Revisions of the same day made the addressees optional, added the purpose "Solve", merged the proposal into the description, replaced the field of the addressees by the assignees of GitHub, and added the subject.

The audit follows the [vocabulary audit](team-meetings-vocabulary.md), whose term "expected outcome" it replaces by "purpose".

## Criteria

- **Effort:** a logistics entry competes with raising the matter orally, so the form is filled in under a minute. A field is required only when the organizer or the addressees cannot act without it.
- **Convention:** a field corresponds to an element that several reference frameworks prescribe.
- **No duplication:** a field is omitted when GitHub already records its information (author, comments), or when another field carries it.

## Reference frameworks

The elements of each framework are cited from general knowledge of its primary text. They were not checked against the texts during this audit.

| Framework | Structure prescribed for a matter |
| --- | --- |
| Committee and board practice | Agenda item with a presenter, a purpose ("for decision", "for discussion", "for information"), a time allotted, a background, a recommendation, and supporting papers |
| Parliamentary procedure (*Robert's Rules of Order*) | Motion: a precise proposal of what the assembly is to do, attributed to its mover |
| Sociocracy (circle method, Sociocracy 3.0) | Driver (the situation and the need), proposal, and review date; agenda items typed as report, exploration or decision |
| Holacracy (tactical meeting) | Tension, processed by asking its owner "what do you need?"; outputs typed as information, request, next-action or project |
| Entrepreneurial Operating System (Level 10 Meeting) | Issue processed in three phases: identify, discuss, solve; the solution becomes a to-do with an owner |
| Decision records (DACI, RFC, architecture decision records) | Context, options considered, recommendation, deadline, and roles: driver, approver, contributors, informed |

## Elements across the frameworks

| Element | Board practice | Robert's Rules | Sociocracy | Holacracy | EOS | Decision records |
| --- | :-: | :-: | :-: | :-: | :-: | :-: |
| Title and owner | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Purpose: decide, discuss or inform | ✓ | | ✓ | ✓ | | |
| Purpose: solve a problem, or request an action | | | | ✓ | ✓ | |
| Background | ✓ | | ✓ | | ✓ | ✓ |
| Proposal | ✓ | ✓ | ✓ | | ✓ | ✓ |
| Alternatives considered | | | | | | ✓ |
| Time allotted | ✓ | | | | | |
| Deadline of the decision | ✓ | | ✓ | | | ✓ |
| Persons concerned | | | | | | ✓ |
| Supporting documents | ✓ | | | | | ✓ |

## Assessment of the former form

The former form held four fields: "Expected outcome", "Duration (minutes)", "Context" and "Proposed resolution".

| Former field | Assessment |
| --- | --- |
| Expected outcome | Kept, renamed "Purpose". The frameworks name the element by what the author asks, and the meanings of the values were left implicit. |
| Duration (minutes) | Removed. The part of a meeting reserved for logistics has one duration for all its entries, so a duration per entry does not change the agenda. |
| Context | Kept, renamed "Description". "Context" suits a decision but not an announcement, whose text is the matter itself. |
| Proposed resolution | Kept, renamed "Proposal", the term common to the frameworks. |
| — | "Deadline" added. It is the information that lets the organizer choose between the next meeting and a later one. |
| — | "Addressees" added. It states whom the entry concerns when it does not concern the whole team, and notifies them. |

## Adopted fields

| Field | Type | Required | Role |
| --- | --- | :-: | --- |
| Title | Text, provided by GitHub | Yes | The matter in one line |
| Purpose | Choice among Inform, Discuss, Decide, Solve | Yes | What the entry expects from its addressees |
| Subject | Choice among Facilities, Computing, Events, People, Practices, Other | No | Domain of the matter, for the review of the process |
| Description | Free text | Yes | The matter itself, with the decision or the solution proposed, if any |
| Links | Free text | No | Documents concerned by the matter |

### Meanings of the purposes

The purposes are distinguished by what the author obtains from the meeting:

| Purpose | Expectation from the addressees | Result |
| --- | --- | --- |
| Inform | No answer, except questions of clarification | The addressees are informed |
| Discuss | Opinions on an open question | The author collects the opinions, and decides alone or posts a later entry to decide |
| Decide | A decision of the team during the meeting | The decision is recorded in the comments of the entry |
| Solve | A solution to a problem that the author cannot solve alone | The solution is recorded in the comments, and a member takes charge of it through an action |

"Discuss" lies between "Inform" and "Decide": it expects more than "Inform", since the addressees answer, and less than "Decide", since the meeting does not commit to a decision. It corresponds to the "exploration" of sociocracy and to the papers "for discussion" of board practice.

"Solve" differs from "Decide" by its starting point and by its result. An entry to decide starts from options that the author can state, and results in a choice. An entry to solve starts from a problem without known solution, and results in an action with a member in charge. It corresponds to the "solve" phase of the Entrepreneurial Operating System, and to the "request" and "next-action" outputs of Holacracy. A problem met in research work, as opposed to a practical matter, belongs to the obstacles of an update.

Each option of the form carries its meaning in its own text, so that the meaning is visible at the moment of the choice.

### Addressees

The members concerned by an entry are designated with the *Assignees* of GitHub, not with a field of the form. A field of a form is only text inside the entry, which a GitHub Project can neither display as a column nor filter, whereas the assignees are a native attribute: chosen in a list, notified, shown in the GitHub Project, and found with the filter "assigned to me". The field *Reviewers* was also considered: it applies to pull requests only.

Two conventions follow. For a logistics entry, an assignee is a member concerned, whereas the usual meaning is a member in charge. An entry without assignee concerns the whole team. Assigning requires the role *Triage* on the repository, which the setup grants to the members.

A field of free text with mentions was first adopted, then replaced. Indeed, GitHub does not offer a mention designating every member of a repository, such as `@all`. Presetting the mention of a team of the organization was considered for that field, and rejected.

### Subject

The subject classifies a logistics entry by domain. It is a field of the form, and not a label: the labels are reserved to the code repositories of the organization, and a domain such as the facilities has meaning for a logistics entry only. Its use is retrospective: it shows, at the review of the process, which domains occupy the meetings.

Two candidates were modified. "Funding" was dropped, since budgets are not addressed with all the members during the meetings. "Resources" was split into "Facilities", for the material resources, and "Computing", for the technical ones.

Labels describing the follow-up of an entry (decision taken, entry carried over, entry blocked) were also considered, and rejected as redundant with the purpose, the state and the field `Scheduled`.

## Elements excluded

| Element | Reason |
| --- | --- |
| Proposal as a separate field | First adopted, then merged into the description: one text area is faster to fill, and the proposal applies to two purposes only. |
| Alternatives considered | Belongs in the description when relevant, since a dedicated field would mostly stay empty. |
| Root cause, driver | Formalisms of the Entrepreneurial Operating System and of sociocracy, disproportionate for logistics. |
| Decision roles (approver, contributors) | The team decides collectively during the meeting. |
| Priority | Redundant with the deadline, and subjective. |
| Supporting documents | Given in the field *Links*. |

## Limits of the forms of GitHub

- **No conditional field:** a field cannot appear only for the purposes that call for it, which weighed against a separate field for the proposal.
- **No date picker:** the deadline is typed as text, in the format stated by the description of the field.
- **No list of members:** a form cannot offer the members of the organization as choices, hence the field of free text with mentions.

## Application

| Location | Change |
| --- | --- |
| `templates/team-workspace/{{ forms_dir }}/meeting-logistics.yml.jinja` | The adopted fields, in the order purpose, subject, description, links. Since 28 November 2026, the deadline, first a field of the form, is set in the date field `Deadline` of the GitHub Project ([location of the links](../_decisions/entry-links.md)) |
| `src/apoikia/meetingboard/` | Reading of the new fields. In addition, the part "Logistics" becomes one step showing all the entries assigned to the meeting, with one timer |
| `templates/team-workspace/team-meetings/config.toml.jinja` | Key `purpose` under `[fields]`, replacing `outcome` |
| `templates/team-workspace/team-meetings/docs/usage/forms.md`, `process.md.jinja` | Table of the purposes, one duration for the whole part |

The checks passed after the changes: the unit tests, and a run of both views in a browser with the sample data.

## Open points

- The notification of the addressees by a mention written in a field of a form is expected, since the answers of a form become the Markdown text of the entry. However, it remains to verify on the first entry.
