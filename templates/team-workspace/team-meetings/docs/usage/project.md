# Project

This document describes the GitHub Project of the meetings: its views, its fields, and the handling of the entries by the organizer. The creation of the Project is covered by the [setup](../administration/setup.md#3-project).

Once posted, an entry is listed in the *Project* tab of the repository. The Project presents the entries through several views: a table shows each entry as a row, and a board shows each entry as a card. In both, selecting an entry opens its page.

## Views

A view is a saved presentation of the entries: a layout, a filter, and possibly a grouping. Deleting or editing a view changes no entry.

| View | Layout | Filter | Grouping | Use |
| ---- | ------ | ------ | -------- | --- |
| Backlog | Table | None | `Status` | All the entries, with their fields |
| Board | Board with `Status` as column field | None | None | State of the entries, including those `In progress` |
| Next meeting | Table | `scheduled:@current` | *Type* | Agenda of the upcoming meeting, by kind of entry |
| Scheduled | Table | `scheduled:>=@current` | `Scheduled` | Entries assigned to each upcoming meeting |

In a filter, `@current` designates the week in progress, which ends with the upcoming meeting.

Each member obtains the entries of which that member is an assignee by typing `assignee:@me` in the filter of a view.

## Fields

Each entry carries the fields below, shown as columns in a table:

| Field | Content | Set by |
| ----- | ------- | ------ |
| `Scheduled` | Meeting to which the entry is assigned | The organizer |
| `Status` | [State](#states) of the entry | GitHub or a member, depending on the state |
| *Assignees* | Members concerned by a logistics entry ([addressees](forms.md#addressees)); [presenter](forms.md#presenter) of a presentation; member in charge of a commitment | The author of the entry |
| *Priority* | Relative importance of the entry, at the discretion of the organizer | The organizer |
| *Created*, *Closed* | Dates at which the entry was posted and closed | GitHub |

The field `Scheduled` is of type *Iteration*: its values are successive weeks, which GitHub adds as time passes. Each week ends on the day of a meeting, and gathers the entries of that meeting.

### States

The field `Status` records the state of an entry:

| State | Meaning | Set by |
| ----- | ------- | ------ |
| Proposed | Posted, and not yet assigned to a meeting | GitHub, when the entry is added to the Project |
| Scheduled | Assigned to a meeting | The organizer, together with the field `Scheduled` |
| In progress | Treatment started, and continued after the meeting: a commitment recorded in the comments remains to fulfil | The scribe, or the member in charge |
| Done | Treated, and closed | GitHub, when the entry is closed |
| Cancelled | Withdrawn without being treated | The member who withdraws the entry |

The dashboard builds the agenda from the field `Scheduled`, and leaves out the entries closed, done or cancelled. A state left at `Proposed` on a scheduled entry therefore has no effect on the meeting.

## Handling of the entries

**Assigning an entry to a meeting.** To build the agenda, the organizer sets the field `Scheduled` of an entry to an upcoming meeting, from the row of the entry in the view *Backlog*, or from the page of the entry. The organizer then sets the state of the entry to `Scheduled`. Once assigned, the entry is listed in the view *Scheduled*, under its meeting.

**Moving or withdrawing an entry from a meeting.** In the view *Scheduled*, dragging the row of an entry under another meeting assigns the entry to that meeting. Emptying the field `Scheduled` withdraws the entry from its meeting; the organizer then sets its state back to `Proposed`.

**Cancelling an entry.** The entry is closed, which sets its state to `Done`; its state is then changed to `Cancelled`.

**Declaring a week without meeting.** A week without meeting is declared from the menu **…** of the Project, under **Settings**, by selecting the field `Scheduled`, then **Insert break**.
