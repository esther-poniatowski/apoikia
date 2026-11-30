# GitHub Project

This document describes the GitHub Project of the meetings: its views, its fields, and the handling of the entries by the organizer. The creation of the GitHub Project is covered by the [setup](../administration/setup.md#3-github-project).

Once posted, an entry is listed in the *Project* tab of the repository. The GitHub Project presents the entries through several views: a table shows each entry as a row, whereas a board shows each entry as a card. In both, selecting an entry opens its page.

## Views

A view is a saved presentation of the entries: a layout, a filter, and possibly a grouping. Deleting or editing a view changes no entry.

| View | Layout | Filter | Arrangement | Use |
| ---- | ------ | ------ | ----------- | --- |
| By week | Board | `is:open` | Columns by `Scheduled` | Open entries of each meeting, side by side |
| Open | Table | `is:open` | Grouped by `Scheduled` | Open entries, with their fields |
| Past presentations | Table | `is:closed reason:completed type:Presentation` | Sorted by `Scheduled` | Presentations given, with their date and their slides |

In the views *By week* and *Open*, the column or the group of an entry shows its [state](#states):

| Column or group | State |
| --------------- | ----- |
| *No Scheduled* | Proposed |
| Week before the upcoming meeting | In progress |
| Week of the upcoming meeting, or later week | Scheduled |

In a filter typed by a member, `@current` designates the week in progress, which ends with the upcoming meeting: `scheduled:@current` keeps the entries of the upcoming meeting.

Each member obtains the entries of which that member is an assignee by typing `assignee:@me` in the filter of a view.

## Fields

Each entry carries the fields below, shown as columns in a table:

| Field | Content | Set by |
| ----- | ------- | ------ |
| `Scheduled` | Meeting to which the entry is assigned | The organizer |
| *Assignees* | Members concerned by a logistics entry ([addressees](forms.md#addressees)); [presenter](forms.md#presenter) of a presentation; member in charge of a task | The author of the entry |
| `Nature` | Nature of a [presentation](forms.md#nature) or of an [update](forms.md#nature-1), or [purpose](forms.md#purpose) of a logistics entry, copied from the answer of its form | GitHub, by an automation of the repository |
| `Deadline` | [Deadline](forms.md#deadline) of a logistics entry or of a presentation | The author of the entry |
| *Priority* | Relative importance of the entry, at the discretion of the organizer | The organizer |
| *Created*, *Closed* | Dates at which the entry was posted and closed | GitHub |

The field `Nature` follows the answer of the form: editing the answer in the text of the entry updates the field, whereas a value changed in the GitHub Project is replaced at the next edit of the entry. In contrast, the field `Deadline` is set in the GitHub Project only.

The field `Scheduled` is of type *Iteration*: its values are successive weeks, which GitHub adds as time passes. Each week ends on the day of a meeting, and gathers the entries of that meeting.

### States

The state of an entry follows from two facts that GitHub records: the meeting to which the entry is assigned, and its closing.

| State | Definition | Reached by |
| ----- | ---------- | ---------- |
| Proposed | Open, and not yet assigned to a meeting | Posting the entry |
| Scheduled | Open, and assigned to the upcoming meeting or to a later one | Assigning the entry to a meeting |
| In progress | Still open after the meeting to which it was assigned: its treatment continues, or a task remains | The passing of the meeting |
| Done | Treated, and closed | Closing the entry |
| Cancelled | Withdrawn without being treated | Closing the entry as *not planned* |

The dashboard shows the state of each entry.

## Handling of the entries

**Assigning an entry to a meeting.** To build the agenda, the organizer sets the field `Scheduled` of an entry to an upcoming meeting, by dragging its card to the column of that meeting in the view *By week*, or from the page of the entry.

**Moving or withdrawing an entry from a meeting.** Dragging the card of an entry to another column assigns the entry to that meeting. Dragging it to the column *No Scheduled* withdraws the entry from its meeting.

**Deferring an entry in progress.** An entry in progress is reviewed at each meeting. Setting its field `Scheduled` to a later meeting defers its review to that meeting.

**Hiding the week of a past meeting.** The view *By week* keeps one column per week, including the weeks of the meetings already held. Once each entry of a past week is closed or moved to a later meeting, open the menu **…** of the column, and select **Hide from view**. A column that still holds an entry in progress stays visible until that entry is closed or assigned to a later meeting.

**Closing an entry.** Once an entry is treated, selecting **Close issue** on its page sets its state to `Done`.

**Cancelling an entry.** On the page of the entry, open the menu attached to the button **Close issue**, and select **Close as not planned**.

**Retrieving a closed entry.** The view *Past presentations* lists the presentations given, with their slides. Since an entry keeps its meeting after its closing, its column `Scheduled` gives the date of each presentation. Typing words of a title in its filter bar narrows the list. The other closed entries remain in the tab **Issues** of the repository, under the filter `is:closed`. Adding `reason:"not planned"` to that filter keeps the cancelled entries.

**Declaring a week without meeting.** A week without meeting is declared from the menu **…** of the GitHub Project, under **Settings**, by selecting the field `Scheduled`, then **Insert break**.
