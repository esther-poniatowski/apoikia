# Setup of the project tracking

This procedure prepares the organization and the GitHub Project of the [project tracking](../usage/tracking.md). The steps must be performed once, in order, by an owner of the organization. They follow the same paths as the [setup of the meetings](../../../team-meetings/docs/administration/setup.md), to which each step refers for the detail of the interface.

## 1. Issue types

Create the issue types `Track` and `Goal`, as described for the [types of the meetings](../../../team-meetings/docs/administration/setup.md#1-issue-types). The types are defined for the whole organization, and are therefore also offered in the other repositories.

> [!CHECK] On a new issue of the repository, the menu **Type** offers `Track` and `Goal`.

## 2. GitHub Project

**Creating the GitHub Project.** Create a GitHub Project from the tab **Projects** of the organization, starting from a *Roadmap*, with the name `Project tracking`. In its settings, enter the short description: "Tracks the research projects of the team on a common timeline, with the goals of each and their progress".

**Adding the dates.** A GitHub Project created from a *Roadmap* holds the fields `Start date` and `Target date`, both of type *Date*; the other fields of the template (`Team`, `Iteration`, `Quarter`) are deleted from the settings of the GitHub Project.

**Adding the field `Nature`.** Add a field named `Nature`, of type *Single select*, whose options are the natures of a track and of a goal, as named in their forms. The workflow of the repository fills it from the answer of the form, as described for the [fields of the meetings](../../../team-meetings/docs/administration/setup.md#3-github-project). A track whose form lists several natures keeps an empty field.

**Defining the states.** In the settings of the GitHub Project, define the options of the field `Status`: `Planned`, `In progress`, `Achieved` and `Dropped`. In the menu **Workflows**, select `Planned` as value of the workflow *Item added to project*, and `Achieved` as value of the workflow *Item closed*.

**Giving access to the members.** In the settings of the GitHub Project, under **Manage access**, set the base role of the members of the organization to *Write*. A form adds an entry to a GitHub Project only when the author of the entry holds this role.

> [!CHECK] A member other than an owner can change a date in the GitHub Project.

## 3. Forms

Publish the forms `project-track.yml` and `project-goal.yml` in the folder `.github/ISSUE_TEMPLATE/` of the repository. Both forms name the GitHub Project `Project tracking` under the key `projects`, so that each track and each goal is added to it.

The repository also holds the entries of the meetings, which their forms add to the [Project of the meetings](../../../team-meetings/docs/administration/setup.md#3-github-project) in the same way. The workflow *Auto-add to project* stays turned off in both GitHub Projects, since it cannot select entries by type.

> [!CHECK] A goal posted from its form is listed in the GitHub Project `Project tracking`, and absent from the GitHub Project of the meetings.

## 4. Views

Create the [views](../usage/tracking.md#views), as described for the [views of the meetings](../../../team-meetings/docs/administration/setup.md#4-views). In the views *Timeline* and *Tracks*, select `Start date` and `Target date` under **Date fields**; in the views *Timeline* and *Goals*, select *Parent issue* under **Group by**.

> [!CHECK] A goal posted as sub-issue of a track, with both dates set, is drawn as a bar in the row of its track.
