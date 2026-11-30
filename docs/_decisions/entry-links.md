---
role: decision
status: stable
index: "[Decisions on apoikia](docs/_decisions/_index.md)"
aliases: [Location of the links and files of an entry]
tags: []
purpose: "chooses where an entry holds its files and its addresses, uniformly across the forms"
id: apoikia-entry-links
---

# Location of the links and files of an entry

**Status**: Decided on 28 November 2026, amended the same day (follow-up moved to the field, deadline moved to the GitHub Project, link on the name of a venue).

## Problem

The forms placed the resources of an entry at three locations. A presentation received its slides in a comment, and the material to read in its description. A production gave its address in a field *Link*, or its file in its description. A goal named its production in its description. Therefore, a reader could not predict where the resource of an entry is found, nor could an author predict where to place it.

## Criteria

- **Predictability:** the resources of any entry are found at one location, whatever its kind.
- **Late addition:** a resource that does not exist at the posting, such as slides, can be added afterwards.
- **Automation:** a program reads the resources of an entry without interpreting free text.
- **Effort:** the author learns one rule, and the form states it.

## Options

| Option | Predictability | Late addition | Automation | Effort |
| --- | --- | --- | --- | --- |
| A. One field *Links* in every form | One location | Edition of the entry, by its author or a person with the role Write | Section of the body, under a fixed heading | One rule |
| B. One field per kind of resource (slides, material, file, address) | One location per kind, which differs between forms | Edition of the entry | Several headings | One rule per form |
| C. Comments | None: the resources are scattered among the discussion | By any member | None | None |
| D. Description | One location, mixed with the text | Edition of the entry | Extraction from free text | One rule, not stated by the form |

## Outcome

Option A is adopted.

- Every form ends with an optional field *Links*, of type text area.
- The field holds one line per resource, each a markdown link with a label that states what the resource is. A file dragged into the field becomes such a link. Another entry is designated by its reference, preceded by its role.
- The description holds text only. The field *Link* of a production is replaced by the field *Links*.
- The field *Follow-up* of a presentation is merged into the field: the earlier presentation is designated by the line `- Follow-up of: #12`. The wording states the direction of the relation, which the label "Follow-up" alone left ambiguous.
- The field concerns the resources of the entry. A name stated in another field may carry the link to its official page, as the venue of a production.
- A resource that arrives after the posting is added by editing the entry, under the heading *Links*.

Option A has one weakness: GitHub reserves the edition of an entry to its author and to the persons with the role Write. Therefore, a presenter who is not the author of the entry posts the link in a comment, then the author moves it to the field.

## Fields rarely filled

The use of the forms showed that the fields *Follow-up* and *Deadline* stay empty in most entries, whereas the field *Links* is almost always filled. Therefore, both were removed from the forms. The follow-up joins the field *Links*. In contrast, the deadline is set in a date field of the GitHub Project, as the dates of a goal are. Indeed, a date stated in a form is free text, which a workflow must copy to the field, and which diverges from it once the field is changed by hand.

The field is placed last, since it is the least often filled at the posting, and since a fixed position spares a search across forms whose other fields differ.

## Application

| Location | Change |
| --- | --- |
| Forms *Logistics*, *Update*, *Presentation*, *Production* (`templates/team-workspace`) and *Goal* (`templates/github`) | Field *Links* added last, mentions of links removed from the descriptions, field *Link* of a production removed |
| `templates/team-workspace/team-meetings/docs/usage/forms.md` | Section *Links*, which states the convention once, and to which the other guides refer |
| `src/apoikia/meetingboard/model.py` | The material of a presentation is the first link of the field *Links*, and of the description for an entry posted before the convention. The follow-up is read from the field *Links*, and the deadline from the field of the GitHub Project |
| `.github/workflows/project-fields.yml` | Text fields are filled, a markdown link being reduced to its label, so that the venue of a production is a column of its GitHub Project |
