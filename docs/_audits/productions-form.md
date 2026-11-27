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
| Nature | Choice among Talk, Poster, Abstract, Article, Preprint, Thesis, Memoir | Yes | Type of the production |
| Date | Text, written as YYYY-MM-DD | Yes | Date of the talk, the presentation, the publication or the defence |
| Venue | Text | No | Conference, journal or institution |
| Other authors | Text | No | Authors outside the team |
| Link | Text | No | DOI or address of the archive that holds the file |
| Track | Text, written as `#12` | No | Research project from which the production arises |
| Description | Free text | No | Abstract, and the file itself when no archive holds it |
| Keywords | Text | No | Retrieval |

Outside the form:

| Element | Location | Reason |
| --- | --- | --- |
| Authors of the team | *Assignees* of the entry | Same convention as for the other entries; filter by member |
| Nature and date as columns | Fields `Nature` and `Date` of the GitHub Project | Filled from the answers by the workflow `project-fields.yml` |
| State | Closing of the entry | A production is a record: its entry is closed as soon as it is posted |

### Values of the nature

- **Thesis and Memoir** are distinct, since a doctoral thesis and a master's memoir differ in scope and in value.
- **Abstract** designates the text submitted to a conference, distinct from the talk or the poster that may follow.
- **Workshop** was set aside: a workshop is an event, whose materials are kept in a repository of their own.
- **Dataset, Software, Report, Teaching** were set aside until a team produces them outside its code repositories.

### Elements set aside

| Element | Reason |
| --- | --- |
| Stage of a publication (in preparation, submitted, published) | Followed by the goals of the project tracking |
| Licence, language, funding | Carried by the archive that holds the file |
| Field named "Location" | Renamed *Link*, since the word could be read as a geographic place |
