---
index: "[[docs/procedures/_index]]"
---

# Setting up the planning of a team

Creates the repository, the issue types, the forms and the GitHub Projects by which a team plans its meetings and tracks its research projects. The procedure applies the rules of [Planning objects](../concepts/planning-objects.md), and relies on the facts of the [reference](../reference/github-planning.md). The forms, the guides and the configuration of the dashboard are rendered from the template `team-workspace`, with the values declared under the key `team_workspace` of the specification of the organization.

The order matters: a form refers to its issue type and to the number of its GitHub Project, so both exist before the form is published.

## Steps

1. **Read the state of the organization** before any change: plan, teams and their roles, issue types, issue fields, GitHub Projects with their fields, views and workflows, files of the repository `.github` and of the planning repository. The GitHub CLI reads all of it (`gh api`, `gh api graphql`), with the scopes `read:project` and `admin:org`.
2. **Create the repository**, private, with a name that designates neither the members nor a GitHub feature. Grant the role *Triage* to the teams of members, so that they assign entries.
3. **Create the issue types**, one per kind of entry, in the settings of the organization.
4. **Create one GitHub Project per system**, link it to the repository, and enter its short description. Set the base role of the members to *Write*, and turn off *Auto-add to project*.
5. **Configure each GitHub Project**: fields, options of `Status`, values of the workflows *Item added to project* and *Item closed*, views. Through the API (scope `project`): fields, options, iterations, layout, filter and visible fields of the views, short description, README. In the interface only: groupings, date fields of a Roadmap, workflows, base role.
6. **Declare the values** of the organization under the key `team_workspace` of the specification (`spec.yml`): name of the repository, name of the team, number of each GitHub Project, weekday and time of the meeting.
7. **Render the repository** from the template `team-workspace`, in a clone of the repository placed beside the clone `github-private`, then commit and push it:

    ```bash
    copier copy --data-file ../github-private/admin/spec.yml --data template=team-workspace gh:esther-poniatowski/apoikia .
    ```

    The rendering writes the forms in the folder of the forms (`.github/ISSUE_TEMPLATE/`), each with its key `type`, its key `projects` and a name prefixed by its system, together with the configuration file of the forms (`config.yml`), which disables blank issues. That file goes to this repository rather than to the repository `.github`, where it would apply to the other repositories.
8. **Configure the discussions**, when they are enabled on the repository: in the tab *Discussions*, the pencil next to *Categories* opens their settings (`…/discussions/categories`). Keep only the categories to which the README of the repository assigns a use, each with a description stating that use. These settings are made in the interface, since the API does not offer an operation on the categories.
9. **Test with one entry per form**, posted first by an owner, then by a member who is not an owner.
10. **Write the README of each GitHub Project** into its settings, from the source view of the rendered file (`team-meetings/README.md`, `project-tracking/README.md`) or through the API, since a text copied from a rendered view doubles every link.

## Gate

For each form, an entry posted by a member who is not an owner carries its issue type, is listed in its GitHub Project with the initial state, and is absent from the other GitHub Projects.

## Failures met

| Symptom | Cause | Remedy |
|---|---|---|
| The view of the current iteration shows the past meeting | The iterations start on the day of the meeting | Make each iteration end on the day of the meeting |
| The interface refuses the first iteration | Its start date is in the past | Create it through the API, or shorten the first iteration |
| An entry reaches the wrong GitHub Project, or both | *Auto-add to project* is on in a GitHub Project of a shared repository | Turn it off, and route by the key `projects` |
| The chooser offers a form twice | A former file remains in the folder of the forms (`.github/ISSUE_TEMPLATE/`) | Delete it |
| A direct link opens the chooser | The file name in the link differs from the published one | Align the two |
| Blank issues disappear from other repositories | `config.yml` was committed to the repository `.github` | Move it to the repository of the planning |
| The links of a GitHub Project README display in full | The text was pasted from a rendered view | Paste the source, or write the field through the API |
| The grouping of a view disappears | Its layout was changed | Set the grouping again in the interface |
| A workflow sets a wrong state after the options of `Status` were edited | The options were replaced without their identifiers | Pass the `id` of each option kept, or select the values of the workflows again |
