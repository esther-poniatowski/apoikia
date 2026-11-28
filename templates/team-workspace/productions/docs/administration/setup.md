# Setup of the productions

This procedure prepares the organization and the GitHub Project of the [productions](../usage/productions.md). The steps must be performed once, in order, by an owner of the organization. They follow the same paths as the [setup of the meetings](../../../team-meetings/docs/administration/setup.md), to which each step refers for the detail of the interface.

## 1. Issue type

Create the issue type `Production`, as described for the [types of the meetings](../../../team-meetings/docs/administration/setup.md#1-issue-types).

> [!CHECK] On a new issue of the repository, the menu **Type** offers `Production`.

## 2. GitHub Project

**Creating the GitHub Project.** Create a GitHub Project named `Productions` from the tab **Projects** of the organization, starting from a *Table*, and link it to the repository. Enter the short description: "Records the productions of the team: talks, posters, abstracts, articles, theses and memoirs, with the place where each is found".

**Giving access to the members.** In the settings of the GitHub Project, under **Manage access**, give the role *Write* to the members, as for the [GitHub Project of the meetings](../../../team-meetings/docs/administration/setup.md#3-github-project).

**Adding the fields filled from the form.** Add a field `Nature`, of type *Single select*, whose options are the [natures](../usage/productions.md#nature) of the form, a field `Date`, of type *Date*, and a field `Venue`, of type *Text*. The workflow `.github/workflows/project-fields.yml` of the repository fills the three from the answers of the form, and reduces a link of the venue to its label, since a field of a GitHub Project shows raw text.

**Configuring the view.** Rename the view *By nature*, group it by `Nature`, sort it by `Date`, and show the columns *Assignees*, `Nature`, `Date` and `Venue`.

## 3. Form and workflow

The form `production.yml` names the GitHub Project under its key `projects`. The workflow of the repository holds two jobs for the productions: one copies the answers *Nature*, *Date* and *Venue* to the fields, the other closes the entry once it is posted.

> [!CHECK] A production posted from its form is closed, and is listed in the GitHub Project with its nature and its date.
