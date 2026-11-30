---
role: decision
status: stable
index: "[Decisions on apoikia](docs/_decisions/_index.md)"
aliases: [Recording of tasks in the meeting system]
tags: []
purpose: "chooses how a task taken during a meeting is recorded and followed"
id: apoikia-team-meetings-tasks
---

# Recording of tasks in the meeting system

**Status**: Decided on 25 November 2026, amended on 27 November 2026 (state derived, part "Follow-up" merged). A team reassesses the choice at the review of its meeting process.

## Problem

During a meeting, members take charge of tasks: sending a document, collecting quotes, testing a procedure. The meeting system must record each task, and make it reappear until it is fulfilled, since a task raised orally and never reviewed is the limitation that the system addresses.

The design first held a fourth kind of entry, "Action", with its issue type and its form. The team members may refuse so binding a format: one entry to create, to assign and to close for each task, however small.

## Criteria

- **Effort during the meeting:** the recording must not interrupt the discussion.
- **Follow-up:** the tasks still open must be listed at the beginning of the following meetings, without reading every entry.
- **Attribution:** each task names the member in charge.
- **Acceptance:** the members must accept the format, or the tasks return to oral statements.

## Options

| Option | Recording | Follow-up |
| --- | --- | --- |
| A. Dedicated entry | One entry of type "Action" per task, created from a form, assigned to the member in charge | List of the open actions |
| B. Dedicated entry above a threshold | As option A, but only for a task to follow at a later meeting; a smaller one stays in a comment | List of the open actions; the smaller tasks are not followed |
| C. Comment and state | A comment on the entry from which the task arises, naming the member; the entry stays open in the state "In progress" | List of the entries in progress |
| D. Checklist | A list of boxes to tick in a comment or in the description of the originating entry | None: GitHub neither lists nor filters the boxes of comments |
| E. Sub-issue | An entry created as a sub-issue of the originating entry | Progress of the sub-issues shown on the parent entry |

## Assessment

| Criterion | A | B | C | D | E |
| --- | :-: | :-: | :-: | :-: | :-: |
| Effort during the meeting | High | Medium | Low | Low | High |
| Follow-up at the following meetings | Yes | Partial | Yes | No | Yes |
| Attribution | Assignee | Assignee | Mention in the comment | Mention in the text | Assignee |
| Acceptance expected | Low | Medium | High | High | Low |

Option C satisfies the four criteria at the lowest cost. It relies on a state that the GitHub Project already holds, "In progress", defined as a treatment started and continued after the meeting. It also keeps the task with the discussion that produced it, whereas a dedicated entry separates them.

Option C has two weaknesses. Several tasks on one entry share a single state, so the entry stays in progress until the last one is fulfilled. A task that does not arise from an entry does not have a place, and requires an entry created for it.

Options A and E fail on acceptance, which motivated the decision. Option D fails on follow-up. Option B keeps the binding format for the tasks that matter most, and adds a threshold to judge at each task.

## Outcome

Option C is adopted.

- A task is recorded in a comment of the entry from which it arises, naming the member in charge (`@name`).
- The entry stays open. Once its meeting has passed, it is in the state "In progress", which is derived and not set by hand.
- The part "Logistics" of each meeting starts with the entries in progress.
- The entry is closed once its tasks are fulfilled.

The kind of entry "Action" is removed: its issue type is deleted from the organization, its form is not published, and the dashboard lists the entries in progress in its place. A task that arises from no entry is posted as a logistics entry.

## Consequences

| Location | Change |
| --- | --- |
| Organization | Issue type "Action" deleted |
| `templates/team-workspace/{{ forms_dir }}/` | Form `action.yml` removed |
| `templates/team-workspace/team-meetings/docs/usage/process.md` | Three kinds of entries; entries in progress reviewed in the part "Logistics"; recording of the tasks |
| `templates/team-workspace/team-meetings/docs/usage/project.md` | View "In progress"; derivation of the states |
| `src/apoikia/meetingboard/` | States derived from the meeting and the closing of each entry; entries in progress at the head of the part "Logistics" |

## Amendment of 27 November 2026

A team asked whether the workflow could be simplified. Two observations followed:

- **The part "Follow-up" duplicated a rule of the part "Logistics".** An entry in progress and a logistics entry not reached during its meeting are the same object: an entry still open after its meeting. One rule covers both: the part "Logistics" treats the entries still open after an earlier meeting, of any kind except the updates, then the logistics entries of the meeting.
- **Every state follows from two recorded facts.** With that rule, the five states are functions of the iteration field and of the closing of the entry:

| State | Derivation |
| --- | --- |
| Proposed | Open, iteration field empty |
| Scheduled | Open, assigned to the upcoming meeting or to a later one |
| In progress | Open, assigned to an earlier meeting |
| Done | Closed with the reason "completed" |
| Cancelled | Closed with the reason "not planned" |

The field `Status` of the GitHub Project is therefore left unused, and its workflows are turned off. The dashboard computes the state of each entry. The GitHub Project keeps three views: a board and a table of the open entries, both arranged by the iteration field, in which the position of an entry shows its state, and a table of the past presentations (`is:closed reason:completed type:Presentation`). One view per state was set aside, as it multiplied the views. Filling `Status` by a scheduled automation was set aside: it requires a dedicated token and a component to maintain, to store a value that is already determined.

An entry whose task is due later is assigned to the meeting of that date, which defers its review.

The term "commitment", judged unclear by the members, is replaced by "task" in this record and in the guides.

## Reassessment

The review of the process examines two signals: tasks forgotten because their entry was closed too early, and entries kept in progress by a single unfulfilled task among several. Either signal reopens option B.
