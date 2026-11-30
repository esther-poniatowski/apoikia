# Setup of the project tracking

This procedure prepares the organization and the GitHub Project of the [project tracking](../usage/tracking.md). The steps 1 to 4 must be performed once, in order, by an owner of the organization. In contrast, the step 5 is repeated for each repository of a research project. Each step refers to the [setup of the meetings](../../../team-meetings/docs/administration/setup.md) for the detail of the interface.

## 1. Issue type

Create the issue type `Goal`, as described for the [types of the meetings](../../../team-meetings/docs/administration/setup.md#1-issue-types). Since the types are defined for the whole organization, they are offered in every repository.

> [!CHECK] On a new issue of a repository, the menu **Type** offers `Goal`.

## 2. GitHub Project

**Creating the GitHub Project.** Create a GitHub Project from the tab **Projects** of the organization, starting from a *Roadmap*, with the name `Project tracking`. In its settings, enter the short description: "Tracks the research projects of the team on a common timeline, with the goals of each and their progress".

**Adding the dates.** A GitHub Project created from a *Roadmap* holds the fields `Start date` and `Target date`, both of type *Date*. The other fields of the template (`Team`, `Iteration`, `Quarter`) are deleted from the settings of the GitHub Project.

**Adding the field `Nature`.** Add a field named `Nature`, of type *Single select*, whose options are the [natures of a goal](../usage/forms.md#nature). The workflow of each project repository fills it from the answer of the form.

**Defining the states.** In the settings of the GitHub Project, define the options of the field `Status`: `Planned`, `In progress`, `Achieved` and `Dropped`. In the menu **Workflows**, select `Planned` as value of the workflow *Item added to project*, and `Achieved` as value of the workflow *Item closed*.

**Giving access to the members.** In the settings of the GitHub Project, under **Manage access**, give the role *Write* to the members. A form adds an entry to a GitHub Project only when the author of the entry holds this role.

> [!CHECK] A member other than an owner can change a date in the GitHub Project.

## 3. Form of the organization

Publish the form *Goal* (`goal.yml`) in the folder of the forms (`.github/ISSUE_TEMPLATE/`) of the repository of the organization named `.github`. GitHub offers the forms of that repository in each repository that lacks a folder of forms of its own. Therefore, a change of the form applies to all the research projects at once. However, a research project repository that adds its own folder of forms loses the form *Goal*, unless the file of the form is copied into that folder. The form names the GitHub Project `Project tracking` under its key `projects`.

> [!CHECK] On a new issue of a project repository, the form *Goal* is offered.

## 4. Views

Create the [views](../usage/tracking.md#views), as described for the [views of the meetings](../../../team-meetings/docs/administration/setup.md#4-views). In the view *Timeline*, select `Start date` and `Target date` under **Date fields**. In both views, select *Repository* under **Group by**.

## 5. Project repository

Each repository of a research project is prepared once, when it is created or forked:

1. **Issues.** In the settings of the repository, enable **Issues**: a fork has them disabled. Leave the wiki and the discussions disabled, since the discussions of the team take place in the repository of the team.
2. **Workflow.** Check that the repository holds the workflow of the fields (`.github/workflows/project-fields.yml`), which a repository created from the template receives. For a fork, the file is added to the original repository, then brought in with **Sync fork**. The workflow runs inside the organization only, so that it remains inactive in the original repository. In the tab **Actions** of a fork, enable the workflows.
3. **Credentials.** The workflow writes to the GitHub Project as the GitHub App described in the [setup of the meetings](../../../team-meetings/docs/administration/setup.md#3-github-project). On the page of the App, add the repository to those on which the App is installed. In the repository, under **Settings**, **Secrets and variables**, **Actions**, add the variable `PROJECT_APP_CLIENT_ID` and the secret `PROJECT_APP_PRIVATE_KEY`. A secret cannot be read back: a new private key is generated on the page of the App when the former file is no longer available.
4. **GitHub Project.** In the tab **Projects** of the repository, link the GitHub Project `Project tracking`.
5. **Access.** Give a role on the repository to each contributor who did not create it.

The credentials are stored in each project repository because, on the Free plan, the secrets defined for the organization are not available to its private repositories. However, a contributor with write access to a repository can read its secrets through a workflow. Therefore, the App is limited to reading issues and writing to the GitHub Projects.

> [!CHECK] A goal posted from its form in the project repository is listed in the GitHub Project `Project tracking`, in the group of its repository, with its nature.
