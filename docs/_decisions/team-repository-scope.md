---
role: decision
status: stable
index: "[Decisions on apoikia](docs/_decisions/_index.md)"
aliases: [Scope of the repository of the team]
tags: []
purpose: "chooses whether the entries of the meetings and of the timeline share one repository"
id: apoikia-team-repository-scope
---

# Scope of the repository of the team

**Status**: Decided on 25 November 2026. The verification of the routing remains open.

## Problem

A private repository holds the entries of the weekly meeting. The [tracking of the research projects](team-timeline-structure.md) adds two kinds of entries, tracks and goals, which need a repository readable by all the members. The entries of the meetings and of the tracking feed two distinct GitHub Projects.

## Criteria

- **Number of repositories:** the members handle as few repositories as possible.
- **Separation of the Projects:** each GitHub Project receives its own entries only.
- **References:** an update of a meeting cites a goal.
- **Cost of the change:** the existing repository, its forms and its documentation keep working.

## Options

| Option | Description |
| --- | --- |
| A. Dedicated repository | A new repository for the tracks and goals, while the repository of the meetings stays unchanged |
| B. Shared repository | One repository with a broader name, holding both families of entries |

## Assessment

| Criterion | A | B |
| --- | :-: | :-: |
| Number of repositories | Two | One |
| Separation of the GitHub Projects | By the workflow *Auto-add* of each GitHub Project | By the key `projects` of each form |
| References | Across repositories (`repository#12`) | Within the repository (`#12`) |
| Cost of the change | None | Renaming, and revision of the routing of the entries |

Option B answers the first criterion, and shortens the references. Its cost lies in the routing: the workflow *Auto-add to project* selects entries by repository, state, label, assignee or reason, and not by issue type, so it cannot separate the two families inside one repository. The separation then relies on the forms: each form names its GitHub Project under the key `projects`, and the workflow *Auto-add* is turned off. This works because blank issues are disabled, so every entry comes from a form. It requires that the members hold the role *Write* on both GitHub Projects.

Renaming is safe: GitHub redirects the former address, and the dashboard reads the GitHub Project by the name of the organization and the number of the GitHub Project, not by the name of the repository.

## Outcome

Option B is adopted: one repository, named `team-workspace`, holds the entries of both GitHub Projects. The entries are routed by the key `projects` of the forms. The name designates a place and its users, and neither the members alone nor a feature of GitHub ([Planning objects](../concepts/planning-objects.md#names)). The template, the local clone and the repository carry this same name. However, the key `team_workspace.repository` of the specification allows another name, when an organization has a reason to differ.

GitHub Projects belong to the organization, not to a repository. Each one is linked to the repository, so that both appear in its tab *Projects*.

## Open points

- **Verification of the routing.** A member who is not an owner posts an entry from a form carrying the key `projects`, and checks that the entry is added to the GitHub Project named. Otherwise, the fallback keeps *Auto-add* in both GitHub Projects and filters every view by type. This fallback does not affect the dashboard, which already ignores the entries of other types.

## Consequences

| Location | Change |
| --- | --- |
| Template `team-workspace` | One repository for the meetings, the project tracking and the discussions |
| Forms of the meetings | Key `projects` naming the GitHub Project of the meetings |
| GitHub Project of the meetings | Workflow *Auto-add to project* turned off |
| Both GitHub Projects | Base role *Write* for the members, link to the repository |
| Specification | Key `team_workspace`, whose member `repository` defaults to `team-workspace` |
