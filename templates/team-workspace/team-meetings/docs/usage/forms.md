# Forms

This document explains the fields of the forms, for the member who posts an entry. It covers the forms of the [kinds of entries](process.md#entries): *Logistics*, *Presentation* and *Update*, and the field [Links](#links) that they share.

## Logistics

A logistics entry raises a practical or organizational matter. Its form asks what the entry expects, from whom, and on what matter:

| Field | Required | Content |
| ----- | :------: | ------- |
| Title | Yes | The matter in one line |
| [Purpose](#purpose) | Yes | What the entry expects from its addressees |
| [Subject](#subject) | No | Domain of the matter |
| [Addressees](#addressees) | No | Members concerned, when the entry does not concern the whole team; set with the *Assignees*, outside the form |
| [Description](#description) | Yes | The matter itself, with the decision or the solution proposed, if any |
| [Links](#links) | No | Documents concerned by the matter |
| [Deadline](#deadline) | No | Date by which the matter must be settled; set in the GitHub Project, outside the form |

### Purpose

The purpose states what the entry expects from its addressees, and therefore how the meeting treats it:

| Purpose | Expectation | Result |
| ------- | ----------- | ------ |
| Inform | No answer: the entry announces a fact or a decision already taken | The addressees are informed, and may ask for clarifications |
| Discuss | Opinions about an open question, without an expected decision | The author collects the opinions, then decides alone or posts a later entry to decide |
| Decide | A choice of the team | The decision is recorded in the comments of the entry, during the meeting or just after |
| Solve | A solution to a problem that the author cannot solve alone | The solution is recorded in the comments, with the member who takes charge of applying it |

Two questions separate the neighbouring purposes:

- **Discuss or Decide:** an entry to decide commits the team to a choice, whereas an entry to discuss leaves the choice open.
- **Decide or Solve:** an entry to decide starts from options that the author can state, whereas an entry to solve starts from a problem without known solution.

### Subject

The subject states the domain of the matter, chosen in a list specific to the logistics entries:

| Subject | Covers |
| ------- | ------ |
| Facilities | Rooms, furniture and equipment |
| Computing | Computing resources, storage, software and cloud services |
| Events | Conferences, workshops, seminars and travel |
| People | Arrivals, departures, recruitment and roles |
| Practices | Working methods of the team, including the meeting itself |
| Other | Any matter outside the domains above |

The subject serves the [review of the process](process.md#review-of-the-process), by showing which domains occupy the meetings. It is shown on the page of the entry and on the dashboard.

### Addressees

The addressees are the members concerned by the entry. They are designated outside the form, with the *Assignees* of GitHub: in the side panel of the page, select **Assignees**, then the members. Each member assigned receives a notification, and finds the entry with the filter "assigned to me".

For a logistics entry, an assignee is therefore a member concerned, not a member in charge. An entry without assignee concerns the whole team, which is the usual case.

### Description

The description states the matter itself: the facts, the question raised, and the constraints known. It may also contain the decision that the author suggests, for an entry to decide, or a possible solution, for an entry to solve.

The members may answer in the comments before the meeting, which shortens the treatment of the entry during the meeting.

For an entry to inform, the description is the announcement.

### Deadline

The deadline is the date by which the matter must be settled. The organizer relies on it to assign the entry to a meeting held before that date.

The form does not hold a field for it, since most entries do not have a time constraint. Once the entry is posted, its author sets the date on the page of the entry: in the panel *Projects*, at the right, the field `Deadline` of the GitHub Project *Team meetings* opens a calendar.

### Example

| Field | Answer |
| ----- | ------ |
| Title | Spring conference: who attends, and who presents the poster |
| Purpose | Decide |
| Subject | Events |
| Assignees | William James, Alan Turing |
| Description | The registration closes on 4 December, and the budget covers three members. Proposal: the members presenting a poster attend. |
| Links | *(empty)* |
| Deadline | 4 December 2026, set after the posting |

## Presentation

A presentation entry proposes a subject to present to the team. Its form asks what kind of content is presented and what it is about:

| Field | Required | Content |
| ----- | :------: | ------- |
| Title | Yes | The subject in one line |
| [Nature](#nature) | Yes | Kind of content presented |
| [Presenter](#presenter) | No | Member who presents, when different from the author; set with the *Assignees*, outside the form |
| [Description](#description-1) | Yes | Summary of the content |
| [Keywords](#keywords) | No | Terms that characterize the subject |
| [Links](#links) | No | Slides, material to read before the meeting, and [earlier presentation](#follow-up) that this one continues |
| [Deadline](#deadline-1) | No | Date before which the presentation must take place; set in the GitHub Project, outside the form |

The form does not ask for a duration: the presentations of a meeting share the time of their [part of the meeting](process.md#holding-the-meeting), to which each presenter adapts.

### Nature

The nature states the kind of content presented, whatever its length:

| Nature | Content |
| ------ | ------- |
| Research | Own work, completed or in progress |
| Literature | Published work of others, from one article to a comparative review |
| Conference | Account of talks attended at a conference or a workshop |
| Tutorial | Method or tool taught to the team |
| Rehearsal | Practice of a talk intended for an outside audience |

### Presenter

The presenter is designated outside the form, with the *Assignees* of GitHub, as the [addressees](#addressees) of a logistics entry are. Several members may be assigned. Without assignee, the author of the entry presents.

### Description

The description summarizes the content of the presentation. It may also contain the questions that the presenter addresses to the team.

### Keywords

The keywords are the terms that characterize the subject, separated by commas. They help to find a presentation among the past entries.

### Follow-up

A presentation that continues an earlier one designates it in the field [Links](#links), by a line that states the direction of the relation: `- Follow-up of: #12` reads "this presentation is the follow-up of the presentation #12". GitHub turns the number into a link, and mentions the new entry on the page of the earlier one.

### Deadline

The deadline is the date before which the presentation must take place. It applies, for instance, to a rehearsal held before a conference. It is set as the [deadline of a logistics entry](#deadline), on the page of the entry.

### Example

| Field | Answer |
| ----- | ------ |
| Title | Rays emitted by the compounds of uranium and thorium: review of the measurements |
| Nature | Literature |
| Assignees | Marie Curie |
| Description | Review of the published measurements of the rays of uranium, and of the electrical method that compares the activity of different compounds. Question: which compounds should the team measure next? |
| Keywords | radioactivity, measurement |
| Links | `- [Slides](https://github.com/...)`<br>`- Follow-up of: #12` |

## Update

An update entry shares recent work or news of a member, read briefly at the beginning of the meeting. Its form asks what kind of news it is, and whether an obstacle arises:

| Field | Required | Content |
| ----- | :------: | ------- |
| Title | Yes | The news in one line |
| [Nature](#nature-1) | Yes | Kind of news |
| [Description](#description-2) | Yes | What was achieved, the next step, and the obstacle met, if any |
| [Obstacle](#obstacle) | No | Box ticked when an obstacle arises |
| [Links](#links) | No | Result or announcement that the update reports |

### Title

The title states the news itself, as a headline that starts with a verb, for instance "Submitted the camera-ready version". The author is recorded by GitHub, so the title does not repeat the name of the member.

### Nature

The nature states the kind of news:

| Nature | Content |
| ------ | ------- |
| Progress | Advanced or obtained a result in ongoing work |
| Dissemination | Made a work public: submitted or published an article, gave a talk or a poster, defended a thesis |
| Recognition | Received a distinction from the community: funding, award, invitation |
| Event | Attended a conference, a workshop, a school or a seminar |
| Collaboration | Started a collaboration, a visit or an exchange with another team |

Two neighbouring kinds of entries take over when the news calls for more than a brief reading: a result that deserves a discussion is proposed as a [presentation](#presentation), and the account of the talks of a conference as a presentation of nature "Conference".

### Description

The description states, in a few lines, what was achieved, the next step, and the obstacle met, if any.

### Obstacle

The box is ticked when a difficulty stated in the description prevents the work from advancing. The dashboard then highlights the update and shows it first, so that the team notices it.

An obstacle of practical order, which requires a solution from the team, is rather posted as a [logistics](#logistics) entry with the purpose "Solve".

### Example

| Field | Answer |
| ----- | ------ |
| Title | Completed two of four simulations of the pattern-formation model |
| Nature | Progress |
| Description | The remaining two have not started, since the queue of the cluster has been full since Monday. A spare allocation of about 40 hours would unblock them. |
| Obstacle | Ticked |

## Links

The field *Links* is the last field of every form of the organization, and the single place of an entry for its files and its addresses. A reader thus finds the resources of any entry at the same place, and the description holds text only.

**Content.** The field holds one line per resource, each a link with a label that states what the resource is:

```markdown
- [Slides](https://github.com/...)
- [Article discussed](https://doi.org/...)
```

A line is written as a dash, the label between square brackets, and the address between parentheses. Another entry is designated by its reference instead, preceded by its relation to the entry, as in `- Production: #19` or `- Follow-up of: #12`.

An external study on which the entry rests, such as an article cited by a production or discussed in a presentation, is designated by a line `- Reference:`, followed by a link whose label states the authors, the year and the title, and whose address is the DOI of the study when it has one:

```markdown
- Reference: [Busse, Wade & Carandini (2009), Representation of concurrent stimuli by population activity in visual cortex](https://doi.org/10.1016/j.neuron.2009.11.004)
```

The references follow the resources of the entry, and are limited to the studies that support it or are central to its discussion.

The field concerns the resources of the entry. A name stated in another field may carry the link to its official page, as the venue of a production.

**Files.** A file, for instance a PDF, is dragged into the field: GitHub stores the file with the entry, and inserts its link, whose label is then adjusted. A file too large to be attached is stored on a storage of the institution, and its address is given as a link.

**Later additions.** A resource that arrives after the posting, such as the slides of a presentation, is added by editing the entry (menu `...` of the entry, then *Edit*), under the heading *Links*. A comment is reserved for the discussion, with one exception: a member who cannot edit the entry of another member posts the link in a comment, and the author moves it to the field.

The content of the field depends on the kind of entry:

| Entry | Content of the field *Links* |
| ----- | ---------------------------- |
| Logistics | Documents concerned by the matter |
| Presentation | Slides, added at the latest the day after the meeting, material to read before the meeting, and earlier presentation that this one continues |
| Update | Result or announcement that the update reports |
| [Production](../../../productions/docs/usage/productions.md) | DOI or address of the archive that holds the production, or the file itself |
| [Goal](../../../project-tracking/docs/usage/forms.md) | Production or other evidence that the goal is reached |
