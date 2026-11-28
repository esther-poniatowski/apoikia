# Forms

This document explains the fields of the forms, for the member who posts an entry of the [project tracking](tracking.md#entries).

## Track

A track presents a research project of the team. Its form asks what the project is, what it aims at, and who carries it out:

| Field | Required | Content |
| ----- | :------: | ------- |
| Title | Yes | Short name by which the team designates the project |
| [Nature](#nature) | Yes | Kind of work |
| [Aim](#aim) | Yes | What the project seeks to establish or to produce |
| [Keywords](#keywords) | No | Terms that characterize the project |
| [Contributors](#contributors) | Yes | Members who work on the project, designated outside the form |
| [Lead](#lead) | No | Member responsible for the project |
| [Collaborators](#collaborators) | No | Partners outside the team |
| [Resources](#resources) | No | Links to the material of the project |

The form asks for no date: the start and the end of the project are [fields of the GitHub Project](tracking.md#fields), set once the track is created.

### Nature

The nature states the kind of work of the project. Several natures may be selected:

| Nature | Content |
| ------ | ------- |
| Experimental | Collection and analysis of new data, on participants or patients |
| Computational | Modelling or simulation, or model-based analysis of existing data |
| Theoretical | Conceptual or formal development, without data |
| Methodological | Development of a method, a tool or a protocol |
| Synthesis | Review or meta-analysis of published work |

### Aim

The aim states what the project seeks to establish or to produce, and by which approach, in a few sentences that start with a verb. It describes the direction of the whole project; the dated results are posted separately, as [goals](tracking.md#entries).

### Keywords

The keywords are the terms that characterize the project, separated by commas. They help to find a track among the entries.

### Contributors

The contributors are designated outside the form, with the *Assignees* of GitHub, in the panel at the right of the entry. Each contributor then finds the track with the filter `assignee:@me`.

### Lead

The lead is the member responsible for the project. The field may be left empty when the project has a single contributor.

### Collaborators

The collaborators are the partners outside the team, with their affiliation, one per line. They have no account in the organization, and therefore cannot be assignees.

### Resources

The resources are links to the material of the project, one per line: the repository of its code, the location of its data, its manuscript.

### Example

| Field | Answer |
| ----- | ------ |
| Title | The chemical basis of morphogenesis |
| Nature | Theoretical, Computational |
| Aim | Explain how patterns arise in a developing organism, by a model of substances that react and diffuse, and by its numerical simulation. |
| Keywords | pattern formation, reaction and diffusion |
| Assignees | Alan Turing |
| Lead | Alan Turing |

## Goal

A goal states a result that a track aims to reach by a date. Its form is short, since a project has many goals:

| Field | Required | Content |
| ----- | :------: | ------- |
| Title | Yes | The result, stated as reached |
| [Nature](#nature-1) | Yes | Kind of result |
| [Description](#description) | No | Result expected, and what allows judging it reached |

The track, the dates and the members in charge are set outside the form, as described in the [handling of the entries](tracking.md#handling-of-the-entries).

### Nature

The nature states the kind of result:

| Nature | Content |
| ------ | ------- |
| Preparation | Design protocol, obtain ethics approval or funding, preregister study |
| Data | Collect or acquire data |
| Analysis | Complete analysis, or establish result |
| Dissemination | Submit or publish article, give talk or poster, defend thesis |
| Resource | Release tool, dataset or protocol |

### Description

The description states the result expected, and what allows judging it reached. It may be left empty when the title suffices, as in "Article submitted".

### Example

| Field | Answer |
| ----- | ------ |
| Title | Simulations of the pattern-formation model completed |
| Nature | Analysis |
| Description | The four planned simulations are run, and their patterns compared with the predictions of the model. |

