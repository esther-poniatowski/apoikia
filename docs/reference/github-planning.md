---
index: "[[docs/reference/_index]]"
---

# GitHub issues and Projects

The planning systems of a team ([Planning objects](../concepts/planning-objects.md)) rely on issue types, issue forms, sub-issues and GitHub Projects. The entries below were collected on 2026-11-25. Each one states its provenance:

- **Doc**: read in the documentation page cited as source;
- **Seen**: observed in an organization on the Free plan, through the interface or the GraphQL API;
- **Open**: assumed, and to verify before relying on it.

## Issue forms

Source: [Syntax for issue forms](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-issue-forms).

| Fact | Provenance |
|---|---|
| A form is a YAML file of the folder of the forms (`.github/ISSUE_TEMPLATE/`), in the default branch of a repository. Other locations are ignored | Seen |
| The top-level keys are fixed: `name`, `description` and `body`, required, and `title`, `labels`, `assignees`, `projects`, `type`, optional. Therefore, a key cannot be renamed | Doc |
| `type` assigns an issue type of the organization, whereas `projects` adds the issue to GitHub Projects, each written as `OWNER/NUMBER` | Seen |
| `projects` acts only when the author holds the role *Write* on the GitHub Project | Doc, open for a member who is not an owner |
| A form does not set a field of a GitHub Project or an issue field. Moreover, it does not offer a date picker or a conditional field | Seen |
| A text area accepts `placeholder` (shown while empty, never submitted) and `value` (pre-filled, submitted when left untouched) | Doc for the two attributes, behaviour open |
| A dropdown accepts several choices with `multiple: true` | Doc, rendering open |
| The answers are written in the body of the issue as `### Label` followed by the answer, `_No response_` when empty, and `- [X]` for a ticked box | Seen for the headings, open for the box |
| The chooser of a repository lists all its forms, sorted by file name, with the `name` and `description` of each. Therefore, a subset cannot be shown | Seen |
| `https://github.com/OWNER/REPO/issues/new?template=FILE.yml` opens one form without the chooser | Open |
| `config.yml` with `blank_issues_enabled: false` removes the blank issue | Seen |
| The forms and the `config.yml` of the repository `.github` apply to every repository lacking its own `ISSUE_TEMPLATE` folder, and to none that has one | Seen |

## Issue types and issue fields

Sources: [Managing issue fields in your organization](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/managing-issue-fields-in-your-organization), [Issue fields are now generally available](https://github.blog/changelog/2026-07-02-issue-fields-are-now-generally-available).

| Fact | Provenance |
|---|---|
| Issue types are defined for the whole organization, and offered in all its repositories | Seen |
| Issue fields are defined for the whole organization, on every plan, with the types single select, text, number and date | Doc |
| Limits: 25 issue fields per organization, 100 options per single select, 10 fields pinned per issue type, 50 fields per GitHub Project | Doc |
| A field pinned to an issue type is shown in the creation window and the side panel of the issues of that type | Doc |
| An issue field holds one value per issue, shared by all GitHub Projects, whereas a field of a GitHub Project holds one value per item of that GitHub Project | Doc |
| A date issue field can serve as date of a Roadmap view | Open |

## Sub-issues and milestones

Source: [Adding sub-issues](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/adding-sub-issues).

| Fact | Provenance |
|---|---|
| A parent issue accepts at most 100 sub-issues, over at most eight levels | Doc |
| A sub-issue may belong to another repository | Doc |
| A milestone belongs to one repository, and has a due date, no start date, no assignee, no type and no number | Seen |
| The creation of a sub-issue from the page of its parent offers the forms of the repository | Open |
| A table or Roadmap view groups its items by parent issue | Open |

## GitHub Projects

Source: [Adding items automatically](https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/adding-items-automatically).

| Fact | Provenance |
|---|---|
| A GitHub Project belongs to the organization. Linking it to a repository lists it in the tab *Projects* of that repository | Seen |
| A new GitHub Project is private | Seen |
| The workflows are a fixed list of built-in ones, and none of them reacts to the change of a field | Seen |
| *Auto-add to project* filters by `is`, `label`, `reason`, `assignee` and `no`, and not by issue type. The Free plan allows one such workflow per GitHub Project, whereas the plan Team allows five | Doc |
| *Item closed* sets its state on every closure, whatever the reason | Open |
| In a filter, `@current` designates the iteration that contains the current day. Thus, `FIELD:>=@current` keeps the current and later iterations | Seen for the storage, effect open |
| `FIELD:<@current` keeps the iterations before the current one, `no:FIELD` keeps the items whose field is empty, and `reason:completed` and `reason:"not planned"` keep the items closed with that reason | Doc ([Filtering projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/filtering-projects)), effect open |
| The interface refuses an iteration starting in the past, whereas the API accepts it | Seen |
| A GitHub Project shows to each person the items of the repositories that person can read | Open |
| A table has a single grouping. The column field of a board is a single select or an iteration, never the issue type | Seen |
| The README of a GitHub Project is shown in a side panel, closed by default. Relative links do not resolve in it | Seen |
| A GitHub Project created from the *Roadmap* template holds the fields `Start date`, `Target date`, `Team`, `Iteration` and `Quarter` | Seen |

### GraphQL API

| Fact | Provenance |
|---|---|
| Reading a GitHub Project requires the scope `read:project`, whereas every mutation requires the scope `project` | Seen |
| `createProjectV2View` and `updateProjectV2View` set the name, the layout, the filter and the visible fields of a view. In contrast, the grouping, the sorting and the date fields of a Roadmap are set in the interface only | Seen |
| `updateProjectV2Field` replaces the options of a single select. An option passed with its `id` keeps its identity, so that the workflows that designate it keep working. In contrast, an option passed without its `id` is recreated, and the items lose their value | Seen |
| `updateProjectV2Field` with `iterationConfiguration` replaces the iterations of an iteration field | Seen |
| `updateProjectV2` sets the short description and the README | Seen |
| The workflows expose their name and whether they are enabled, not their filter or the value that they set. Moreover, they cannot be turned on or off through the API | Seen |
| The base role of the members on a GitHub Project is not exposed | Seen |

## Organization and repositories

| Fact | Provenance |
|---|---|
| Forbidding the creation of public repositories alone requires GitHub Enterprise Cloud | Doc |
| Renaming a repository redirects its former address, until a repository takes the former name | Seen |
| The role *Triage* is granted per repository, under **Settings → Collaborators and teams**, and allows assigning issues | Seen |
| Several assignees on an issue of a private repository on the Free plan | Open |

## Repositories, secrets and forks

Sources: [Using secrets in GitHub Actions](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets), [Creating a default community health file](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file).

| Fact | Provenance |
|---|---|
| With the base permission `none`, a member reads only the repositories created by that member and those on which a team or the member holds a role | Seen for the setting, effect open |
| Organization-level secrets and variables are not accessible by private repositories on the Free plan | Doc |
| A secret cannot be read back once stored. Therefore, a lost private key is replaced by a new one, since a GitHub App accepts several private keys | Seen |
| A contributor with write access to a repository can read its secrets through a workflow | Open |
| Two workflow runs started by the same issue (`opened`, `typed`) may add it to a GitHub Project at the same moment. In that case, the second addition is refused with "Content already exists in this project" | Seen |
| A fork has its issues disabled by default, and its workflows are not run until enabled | Seen for the issues, open for the workflows |
| A fork does not follow its original; **Sync fork** brings in the commits of the original | Open |
| The fork of a private repository is removed when its original is deleted | Open |
| A repository cannot be transferred to an account that holds a fork of it | Open |
