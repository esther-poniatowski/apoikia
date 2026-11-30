---
role: decision
status: stable
index: "[Decisions on apoikia](docs/_decisions/_index.md)"
aliases: [Structure of the timeline of the research projects]
tags: []
purpose: "chooses how GitHub represents the research projects of a team and their goals on a common time axis"
id: apoikia-team-timeline-structure
---

# Structure of the timeline of the research projects

**Status**: Decided on 25 November 2026. Amended on 28 November 2026: a research project is a repository, and the tracks are removed.

## Problem

A team develops several research projects in parallel, each with several contributors. The reference is a poster with one row per research project, showing its milestones, its goals and its progress, which a page on GitHub replaces, read and updated by every member.

Some research projects do not have a repository, so the object that represents a research project cannot be a repository.

## Criteria

- **Object per research project:** each research project has a page of its own, with a description, contributors and a discussion, and receives its own items.
- **Common time axis:** all the research projects appear in one view, one row each.
- **Independence from repositories:** a research project without code is represented like the others.
- **Typed and referenced items:** an item has an issue type, and a number that other entries cite.
- **Familiarity:** the members, unfamiliar with GitHub, handle few concepts.

## Options

**Container of a research project.**

| Option | Representation of a research project |
| --- | --- |
| A. Repository | One repository per research project, holding its items as issues |
| B. GitHub Project | One GitHub Project per research project |
| C. Field | One option of a single-select field of a common GitHub Project |
| D. Milestone | One milestone of a common repository, gathering the items |
| E. Parent issue | One issue of a common repository, whose sub-issues are the items |

**Nature of the items.** Draft items of the GitHub Project, or issues.

**Name of the items.** Phase, Milestone or Goal.

## Assessment

| Criterion | A | B | C | D | E |
| --- | :-: | :-: | :-: | :-: | :-: |
| Object per research project | Yes | Yes | No | Partial | Yes |
| Common time axis | Yes | No | Yes | Yes | Yes |
| Independence from repositories | No | Yes | Yes | Yes | Yes |
| Typed and referenced items | Yes | Yes | Yes | Yes | Yes |
| Familiarity | Low | Low | High | Medium | Medium |

Option A multiplies the repositories and their access settings. Option B loses the common axis, since a Roadmap view reads a single GitHub Project. Option C is the simplest, but an option of a field does not have a page, a description or a discussion. Option D gives a page listing the items and a completion rate, but a milestone does not have an assignee, a type or a number, has a due date without a start date, and belongs to a single repository. Option E satisfies every criterion except the last, at the cost of one concept, the relation of a sub-issue to its parent. It also accepts sub-issues posted in another repository of the organization, so a research project with a code repository keeps some items there.

Draft items are the lightest, but do not have a type, comments or a number. Issues are preferred for these three properties.

"Phase" names an interval of work within a sequence, and describes an activity rather than a result. "Milestone" names a dated achievement, and collides with the milestones of GitHub. "Goal" names a result to reach by a date, covers both a dated achievement and a result prepared over a period, and does not collide with a term of GitHub.

## Outcome

Option E is adopted, with issues.

- A research project is an issue of type `Track`, in a repository readable by all the members ([scope of the repository](team-repository-scope.md)). Its assignees are its contributors.
- A result aimed at is an issue of type `Goal`, sub-issue of its track, with the date fields `Start date` and `Target date` and a state among `Planned`, `In progress`, `Achieved` and `Dropped`.
- A private organization GitHub Project, named `Project tracking`, gathers the tracks and the goals. A Roadmap view of the goals, grouped by parent issue, shows one row per track. In addition, since the dates of a track bound those of its goals, a Roadmap view of the tracks shows each project over its duration.
- The milestones of GitHub remain reserved to the code repositories, for instance for the versions of a package.

The name `Track` avoids the collision of "Project" with the GitHub Projects.

## Consequences

| Location | Change |
| --- | --- |
| Organization | Issue types `Track` and `Goal`, a second private GitHub Project |
| `templates/team-workspace/{{ forms_dir }}/` | Forms `project-track.yml` and `project-goal.yml` |
| `templates/team-workspace/project-tracking/docs/usage/tracking.md` | Entries, fields, states, views and handling |
| `templates/team-workspace/project-tracking/docs/administration/setup.md` | Procedure of creation |

## Amendment of 28 November 2026

A team reported that a research project was associated both to a parent entry, its track, and to a repository holding its code, and asked for one place per project. The outcome is revised:

- **A research project is a repository** of the organization, which holds its code, its documentation and its goals. Therefore, the issue type `Track` and its form are removed, and the README of the repository states the aim of the project.
- **A goal is an issue of the repository of its project.** The GitHub Project gathers the goals of all the repositories, and its views group them by the built-in field *Repository*, in place of the parent issue. A view of the projects themselves, one bar per project, no longer exists.
- **A step is an optional sub-issue of a goal.** Milestones were considered again as the representation of a goal, with issues as steps. They were set aside: a milestone is not an item of a GitHub Project, and does not carry a start date, an assignee, a thread of comments or a history of its changes.
- **The form is published once,** in the repository `.github` of the organization, which offers it in every repository without forms of its own. A copy shipped in the template repository would not receive later changes.
- **The automation is installed per repository:** a calling file, shipped by the template repository, and the credentials of the GitHub App. The secrets of an organization are not available to its private repositories on the Free plan, so each repository stores a copy, readable by its contributors with write access.
- **Visibility follows the access to the repositories.** Reading the entries of a repository requires reading its files. With a base permission `none`, the timeline is complete for the owners only, and each member reads the projects to which that member has access.
- **An existing repository** developed under a personal account is forked into the organization, then transferred when the project ends.

The objections first raised against the repository as the unit, and the answers that removed them:

| Objection | Answer |
| --- | --- |
| A project without code does not have a repository | A repository with a README, documentation and planning entries is a legitimate project space |
| A project spans several repositories | One repository with folders is the default, whereas a second repository is linked from the README, without submodules |
| A shared tool does not belong to a project | It is a project of its own, or stays outside the tracking |
| The forms must exist in every repository | Forms of the organization, in its repository `.github` |
| The workflow and its credentials must be installed in every repository | Accepted as a step of the preparation of a repository, with a bounded exposure of the key |

| Location | Change |
| --- | --- |
| Organization | Issue type `Track` removed, base permission `none` |
| `templates/github/.github/ISSUE_TEMPLATE/goal.yml.jinja` | Form of a goal, as a form of the organization |
| `templates/team-workspace/{{ forms_dir }}/` | Forms `project-track.yml` and `project-goal.yml` removed |
| `templates/team-workspace/project-tracking/` | Guides rewritten: repositories, goals, steps, preparation of a project repository |

## Reassessment

Two signals reopen option C: goals posted outside any track, and members who avoid posting goals because of the relation to the parent issue. The grouping of a Roadmap view by parent issue is taken from the documentation of GitHub, and is to confirm at the setup.
