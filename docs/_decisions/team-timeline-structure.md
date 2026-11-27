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

**Status**: Decided on 25 November 2026.

## Problem

A team develops several research projects in parallel, each with several contributors. The reference is a poster with one row per research project, showing its milestones, its goals and its progress, which a page on GitHub replaces, read and updated by every member.

Some research projects have no repository, so the object that represents a research project cannot be a repository.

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

Option A multiplies the repositories and their access settings. Option B loses the common axis, since a Roadmap view reads a single GitHub Project. Option C is the simplest, but an option of a field has no page, no description and no discussion. Option D gives a page listing the items and a completion rate, but a milestone has no assignee, no type and no number, has a due date without a start date, and belongs to a single repository. Option E satisfies every criterion except the last, at the cost of one concept, the relation of a sub-issue to its parent. It also accepts sub-issues posted in another repository of the organization, so a research project with a code repository keeps some items there.

Draft items are the lightest, but have no type, no comments and no number. Issues are preferred for these three properties.

"Phase" names an interval of work within a sequence, and describes an activity rather than a result. "Milestone" names a dated achievement, and collides with the milestones of GitHub. "Goal" names a result to reach by a date, covers both a dated achievement and a result prepared over a period, and collides with nothing.

## Outcome

Option E is adopted, with issues.

- A research project is an issue of type `Track`, in a repository readable by all the members ([scope of the repository](team-repository-scope.md)). Its assignees are its contributors.
- A result aimed at is an issue of type `Goal`, sub-issue of its track, with the date fields `Start date` and `Target date` and a state among `Planned`, `In progress`, `Achieved` and `Dropped`.
- A private organization GitHub Project, named `Project tracking`, gathers the tracks and the goals. A Roadmap view of the goals, grouped by parent issue, shows one row per track; a Roadmap view of the tracks shows each project over its duration, since the dates of a track bound those of its goals.
- The milestones of GitHub remain reserved to the code repositories, for instance for the versions of a package.

The name `Track` avoids the collision of "GitHub Project" with the GitHub Projects of GitHub.

## Consequences

| Location | Change |
| --- | --- |
| Organization | Issue types `Track` and `Goal`; a second private GitHub Project |
| `templates/team-workspace/{{ forms_dir }}/` | Forms `project-track.yml` and `project-goal.yml` |
| `templates/team-workspace/project-tracking/docs/usage/tracking.md` | Entries, fields, states, views and handling |
| `templates/team-workspace/project-tracking/docs/administration/setup.md` | Procedure of creation |

## Reassessment

Two signals reopen option C: goals posted outside any track, and members who avoid posting goals because of the relation to the parent issue. The grouping of a Roadmap view by parent issue is taken from the documentation of GitHub, and is to confirm at the setup.
