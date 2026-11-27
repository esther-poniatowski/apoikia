---
role: decision
status: stable
index: "[Decisions on apoikia](docs/_decisions/_index.md)"
aliases: [Recording of commitments in the meeting system]
tags: []
purpose: "chooses how a commitment taken during a meeting is recorded and followed"
id: apoikia-team-meetings-commitments
---

# Recording of commitments in the meeting system

**Status**: Decided on 25 November 2026. A team reassesses the choice at the review of its meeting process.

## Problem

During a meeting, members commit to tasks: sending a document, collecting quotes, testing a procedure. The meeting system must record each commitment, and make it reappear until it is fulfilled, since a commitment raised orally and never reviewed is the limitation that the system addresses.

The design first held a fourth kind of entry, "Action", with its issue type and its form. The team members may refuse so binding a format: one entry to create, to assign and to close for each commitment, however small.

## Criteria

- **Effort during the meeting:** the recording must not interrupt the discussion.
- **Follow-up:** the commitments still open must be listed at the beginning of the following meetings, without reading every entry.
- **Attribution:** each commitment names the member in charge.
- **Acceptance:** the members must accept the format, or the commitments return to oral statements.

## Options

| Option | Recording | Follow-up |
| --- | --- | --- |
| A. Dedicated entry | One entry of type "Action" per commitment, created from a form, assigned to the member in charge | List of the open actions |
| B. Dedicated entry above a threshold | As option A, but only for a commitment to follow at a later meeting; a smaller one stays in a comment | List of the open actions; the smaller commitments are not followed |
| C. Comment and state | A comment on the entry from which the commitment arises, naming the member; the entry stays open in the state "In progress" | List of the entries in progress |
| D. Checklist | A list of boxes to tick in a comment or in the description of the originating entry | None: GitHub neither lists nor filters the boxes of comments |
| E. Sub-issue | An entry created as a sub-issue of the originating entry | Progress of the sub-issues shown on the parent entry |

## Assessment

| Criterion | A | B | C | D | E |
| --- | :-: | :-: | :-: | :-: | :-: |
| Effort during the meeting | High | Medium | Low | Low | High |
| Follow-up at the following meetings | Yes | Partial | Yes | No | Yes |
| Attribution | Assignee | Assignee | Mention in the comment | Mention in the text | Assignee |
| Acceptance expected | Low | Medium | High | High | Low |

Option C satisfies the four criteria at the lowest cost. It relies on a state that the Project already holds, "In progress", defined as a treatment started and continued after the meeting. It also keeps the commitment with the discussion that produced it, whereas a dedicated entry separates them.

Option C has two weaknesses. Several commitments on one entry share a single state, so the entry stays in progress until the last one is fulfilled. A commitment that arises from no entry has no place, and requires an entry created for it.

Options A and E fail on acceptance, which motivated the decision. Option D fails on follow-up. Option B keeps the binding format for the commitments that matter most, and adds a threshold to judge at each commitment.

## Outcome

Option C is adopted.

- A commitment is recorded in a comment of the entry from which it arises, naming the member in charge (`@name`).
- The entry stays open, and its state is set to "In progress".
- The first part of each meeting, "Follow-up", reviews the entries in progress.
- The entry is closed once its commitments are fulfilled.

The kind of entry "Action" is removed: its issue type is deleted from the organization, its form is not published, and the dashboard lists the entries in progress in its place. A commitment that arises from no entry is posted as a logistics entry.

## Consequences

| Location | Change |
| --- | --- |
| Organization | Issue type "Action" deleted |
| `templates/team-workspace/{{ forms_dir }}/` | Form `action.yml` removed |
| `templates/team-workspace/team-meetings/docs/usage/process.md` | Three kinds of entries; part "Follow-up"; recording of the commitments |
| `templates/team-workspace/team-meetings/docs/usage/project.md` | View "In progress"; meaning of the state |
| `src/apoikia/meetingboard/` | Part "Follow-up", listing the entries in progress with the member in charge and the deadline |

## Reassessment

The review of the process examines two signals: commitments forgotten because their entry was closed too early, and entries kept in progress by a single unfulfilled commitment among several. Either signal reopens option B.
