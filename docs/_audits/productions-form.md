---
role: audit
status: stable
index: "[Audits of apoikia](docs/_audits/_index.md)"
aliases: [Form of the production entries]
tags: []
purpose: "checks the fields of the production form against reference schemes for scholarly outputs, and fixes the fields adopted"
---

# Form of the production entries

## Audit state

This audit assesses the fields of the form *Production* of the planning repository, which records a document produced by members of a team for an outside audience: slides of a talk, poster, abstract, article, thesis or memoir. The audit was conducted on 27 November 2026.

The audit applies the criteria of the [audit of the logistics form](team-meetings-logistics-form.md): effort, convention, and no duplication.

## Reference schemes

The elements of each scheme are cited from general knowledge. They were not checked against primary texts during this audit.

| Scheme | Structure prescribed for an output |
| --- | --- |
| HAL | Type of document (article, communication in a conference, poster, thesis, memoir, report, software), authors with their affiliations, title, date, venue, file or link |
| Zenodo | Type of upload (publication, poster, presentation, dataset, software, lesson), creators, title, date, description, keywords, related identifiers, licence |
| DataCite | Mandatory: identifier, creators, title, publisher, year, type. Recommended: subject, date, description, related identifier |

## Elements across the schemes

| Element | HAL | Zenodo | DataCite |
| --- | :-: | :-: | :-: |
| Title | ✓ | ✓ | ✓ |
| Type | ✓ | ✓ | ✓ |
| Authors | ✓ | ✓ | ✓ |
| Date | ✓ | ✓ | ✓ |
| Venue or publisher | ✓ | | ✓ |
| Identifier or link | ✓ | ✓ | ✓ |
| Description | ✓ | ✓ | ✓ |
| Keywords | ✓ | ✓ | ✓ |
| Related item | | ✓ | ✓ |
| Licence | ✓ | ✓ | |

## Adopted fields

| Field | Type | Required | Role |
| --- | --- | :-: | --- |
| Title | Text, provided by GitHub | Yes | Title of the production |
| Nature | Choice among Talk, Poster, Abstract, Article, Preprint, Thesis, Preregistration, Report | Yes | Type of the production |
| Date | Text, written as YYYY-MM-DD | Yes | Date of the talk, the presentation, the publication or the defence |
| Venue | Text | No | Conference, journal or institution, whose name may carry the link to its official page. The name is copied without the link to a text field of the GitHub Project |
| Authors | Text | Yes | All the authors, in the order of the production |
| Track | Text, written as `#12` | No | Research project from which the production arises |
| Description | Free text | No | Abstract or summary |
| Keywords | Text | No | Retrieval |
| Links | Free text | No | DOI or address of the archive that holds the production, or the file itself |

Outside the form:

| Element | Location | Reason |
| --- | --- | --- |
| Members to notify | *Assignees* of the entry | Filter by member. However, an assignee is notified, so a frequent co-author may be left out |
| Nature and date as columns | Fields `Nature` and `Date` of the GitHub Project | Filled from the answers by the workflow `project-fields.yml` |
| State | Closing of the entry | A production is a record: its entry is closed as soon as it is posted |

### Values of the nature

- **Thesis** designates the doctoral thesis only. A master's memoir differs in scope and in value, and is recorded as a report.
- **Abstract** designates the text submitted to a conference, distinct from the talk or the poster that may follow.
- **Preregistration** was added at the first use of the form: the plan of a study, written before the study is conducted, fitted none of the other natures.
- **Workshop** was set aside: a workshop is an event, whose materials are kept in a repository of their own.
- **Report** was added for a manuscript that is neither published nor deposited: a master's memoir, a review or an internship report. A separate nature for the memoir was first adopted, then merged into this one.
- **Dataset, Software, Teaching** were set aside until a team produces them outside its code repositories.

### Elements set aside

| Element | Reason |
| --- | --- |
| Stage of a publication (in preparation, submitted, published) | Followed by the goals of the project tracking |
| Licence, language, funding | Carried by the archive that holds the file |
| Field named "Location" | Renamed *Link*, since the word could be read as a geographic place, then replaced by the field *Links* shared by every form ([location of the links](../_decisions/entry-links.md)) |
