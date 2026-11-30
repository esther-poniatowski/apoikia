---
role: audit
status: stable
index: "[Audits of apoikia](docs/_audits/_index.md)"
aliases: [Form of the presentation entries]
tags: []
purpose: "checks the fields of the presentation form against reference frameworks, and fixes the fields adopted"
---

# Form of the presentation entries

## Audit state

This audit assesses the fields of the form *Presentation* of the planning repository. The audit was conducted on 18 November 2026, and its decisions are applied to the form, the dashboard and the documentation of the template `team-workspace`.

The audit applies the criteria of the [audit of the logistics form](team-meetings-logistics-form.md): effort, convention, and no duplication.

## Reference frameworks

The elements of each framework are cited from general knowledge. They were not checked against primary texts during this audit.

| Framework | Structure prescribed for a presentation |
| --- | --- |
| Conference submissions | Title, presenter, type of contribution (talk, poster, tutorial), abstract, keywords, duration |
| Seminar announcements | Title, speaker, abstract, date |
| Journal club | Reference of the article, reason for the choice, questions for the discussion |
| Structured abstracts (IMRaD) | Background, methods, results, conclusion |
| Critical Response Process (L. Lerman) | The presenter states the questions on which feedback is wanted, before the discussion |
| Narrative memos read before a meeting | A document circulated in advance, read by all before discussing |

## Elements across the frameworks

| Element | Conference | Seminar | Journal club | Critical Response | Pre-read memo |
| --- | :-: | :-: | :-: | :-: | :-: |
| Title and presenter | ✓ | ✓ | ✓ | ✓ | ✓ |
| Nature of the contribution | ✓ | | ✓ | | |
| Abstract | ✓ | ✓ | | | |
| Duration | ✓ | | | | |
| Question addressed to the audience | | | ✓ | ✓ | |
| Material to read beforehand | | | ✓ | | ✓ |
| Date | | ✓ | | | |
| Keywords | ✓ | | | | |

## Assessment of the former form

The former form held six fields: "Format", "Duration (minutes)", "Abstract", "Objective", "Requested feedback" and "Pre-read".

| Former field | Assessment |
| --- | --- |
| Format | Replaced by "Nature". The values mixed a length ("Lightning talk", "Deep dive"), already given by the duration, with a kind of content ("Paper review", "Tutorial"), and several were idioms. |
| Duration (minutes) | Removed. The duration is fixed by the meeting, and the presenters adapt to it: the presentations of a meeting share the time of their part. |
| Abstract, Objective | Merged into "Description", as description and proposal in the logistics form. |
| Requested feedback | Merged into "Description". A separate field "Question" was proposed, on the model of the Critical Response Process, and dropped for a shorter form. |
| Pre-read | Given in the field *Links*, after being first merged into "Description". |

## Adopted fields

| Field | Type | Required | Role |
| --- | --- | :-: | --- |
| Title | Text, provided by GitHub | Yes | The subject in one line |
| Nature | Choice among Research, Literature, Conference, Tutorial, Rehearsal | Yes | Kind of content presented |
| Description | Free text | Yes | Summary of the content, with the questions addressed to the team, if any |
| Keywords | Text | No | Terms that characterize the subject |
| Links | Free text | No | Slides, material to read before the meeting, and earlier presentation that this one continues |

The presenter is designated with the *Assignees* of GitHub. Without assignee, the author presents.

### Values of the nature

Each value is defined by a kind of content, independently of the length:

| Value | Content | Origin |
| --- | --- | --- |
| Research | Own work, completed or in progress | — |
| Literature | Published work of others, from one article to a comparative review | Generalizes "Article", first proposed on the model of the journal club |
| Conference | Account of talks attended at a conference or a workshop | Added on request, and first named "Report", which did not state what is reported |
| Tutorial | Method or tool taught to the team | Conference submissions |
| Rehearsal | Practice of a talk intended for an outside audience | — |

"Nature" was preferred to "Format", which suggested the length, and to "Kind", which designates the kinds of entries.

### Follow-up

The field *Follow-up* was removed on 28 November 2026, since it stayed empty in most entries: the earlier presentation is designated in the field *Links*, by the line `- Follow-up of: #12` ([location of the links](../_decisions/entry-links.md)). The deadline was removed from the form on the same ground, and is set in the date field `Deadline` of the GitHub Project. The paragraph below records the initial choice.

A presentation may continue an earlier one. The field holds the number of the earlier entry, which GitHub turns into a link visible on both entries. The native relations between issues (sub-issues) were not retained: they express a hierarchy, not a sequence.

### Slides

The file of a presentation is attached to its entry, and stored only there. Storing the files in a folder of the repository, with a link in the entry, was considered and rejected: a single policy is kept, and an attachment stays with the entry.

The slides were first attached in a comment, since they rarely exist when the presentation is proposed, and since a presenter who is not the author cannot edit the entry. They are now placed in the field *Links*, by a later edition of the entry: the decision on the [location of the links](../_decisions/entry-links.md) gives one location to the resources of every kind of entry.

## Elements excluded

| Element | Reason |
| --- | --- |
| Duration | Fixed by the meeting |
| Question as a separate field | Merged into the description |
| Structured abstract | Too heavy for an internal presentation |
| Date | Set by the organizer, with the field `Scheduled` |

## Application

| Location | Change |
| --- | --- |
| `templates/team-workspace/{{ forms_dir }}/meeting-presentation.yml.jinja` | The adopted fields, in the order nature, description, keywords, links |
| `src/apoikia/meetingboard/` | Reading of the new fields. In addition, the presentations of a meeting share the duration of their part equally, each with its timer |
| `templates/team-workspace/team-meetings/config.toml.jinja` | Key `nature` under `[fields]`, replacing `format` and `duration` |
| `templates/team-workspace/team-meetings/docs/usage/forms.md` | Section on the form |
| `templates/team-workspace/team-meetings/docs/usage/process.md.jinja` | One duration per part, shared by its presentations |

The checks passed after the changes: the unit tests, and a run of both views in a browser with the sample data.

## Open points

- "Conference" names the source of the content, and may be confused with "Rehearsal", which prepares a talk given at a conference. Therefore, the descriptions of the two values separate them.
- The equal sharing of the time between the presentations of a meeting is a rule of the dashboard, which the team may replace by another convention.
