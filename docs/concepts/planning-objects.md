---
index: "[[docs/concepts/_index]]"
---

# Planning objects

A team plans collective work on GitHub: its meetings, the progress of its research projects. GitHub offers several objects that overlap (labels, issue types, issue fields, fields of a GitHub Project, milestones, sub-issues), and the same information can be stored in several of them. This note states which object holds which information, with the rationale. The facts on which the rules rely are listed in the [reference](../reference/github-planning.md).

## Rules

- **One repository, one GitHub Project per system.** The entries of all the planning systems of a team are issues of a single private repository, readable by all the members. Each system has its own private GitHub Project. Thus, a team handles one repository, and an entry of one system cites an entry of another by its number. ([Decision](../_decisions/team-repository-scope.md))
- **The kind of an entry is its issue type.** Labels remain reserved to the code repositories, where they follow the prefixes of the commit messages. A category that exists inside one kind only (the subject of a logistics matter, the nature of a presentation) is a dropdown of the form of that kind.
- **The form routes the entry.** Each form names its GitHub Project under the key `projects`, and blank issues are disabled, so every entry reaches its GitHub Project and no other. The workflow *Auto-add to project* stays off: it cannot select entries by type.
- **A value is stored once.** When a state follows from another value, it is derived, not stored: an entry is scheduled when its iteration field holds a meeting. Storing the state as well creates two values to synchronize by hand, since no workflow reacts to the change of a field.
- **A field specific to one GitHub Project is a field of that GitHub Project.** Since issue fields of the organization appear on the issues of every repository, they suit a value that describes the issue itself and that every GitHub Project shares. Dates and states that have a meaning in one GitHub Project only stay in that GitHub Project.
- **A container without repository is a parent issue.** A research project that does not have a repository is an issue, and its items are its sub-issues. The parent has a page, assignees and a discussion, which an option of a field lacks. Milestones remain reserved to the code repositories, for instance for the versions of a package. ([Decision](../_decisions/team-timeline-structure.md))
- **An iteration ends with its event.** The iteration of a weekly meeting starts the day after a meeting and ends on the day of the next one, so that the filter `@current` designates the upcoming meeting until it is held.
- **The lightest record that is followed.** A task taken in a meeting is a comment on its entry, which stays open and is reviewed at the following meetings, and not an entry of its own: a binding format that the members do not accept returns the tasks to oral statements. ([Decision](../_decisions/team-meetings-tasks.md))
- **Each enabled feature has a stated use.** A feature of the repository that the members can reach (issues, discussions, wiki) is either assigned to one need in the README of the repository, or disabled. Each category of Discussions kept is assigned in the same way, and the others are deleted. Discussions hold the exchanges that do not expect a decision, whereas a matter treated at a meeting, decided or followed is an issue. Converting an issue into a discussion removes it from its GitHub Project and cannot be undone.
- **Display without publication.** A page shown during a meeting reads the GitHub Project on the machine of the person presenting, with that person's credentials, and does not write to GitHub. Thus, private GitHub Pages and a GitHub App are unnecessary.

## Names

A name is checked against the vocabulary of GitHub before adoption, since a collision misleads the members:

| Candidate | Collision | Name adopted |
|---|---|---|
| "Project", for a research project | The GitHub Projects | "Research project", held by a repository; "Track" was first used for an entry that represented it |
| "Milestone", for a dated result | The milestones of GitHub | "Goal" |
| `team`, for the repository of the planning | The teams of GitHub, and the members themselves | `team-workspace`, which designates a place |
| `activities`, for the same repository | No collision, but an ambiguous word: scientific, social or administrative activities | `team-workspace` |
| "Action", for a task | GitHub Actions | None: the kind was removed |

A name is also a single term where possible, and a noun of the same form as its neighbours (for instance `staff`, `phd`, `interns`, or `Logistics`, `Update`, `Presentation`).

## Limits accepted

- The forms of all the systems appear together in the chooser of the repository. Their names carry a prefix per system, and the documentation links each form directly.
- A category entered in a form is text of the issue: the views of a GitHub Project cannot filter or group by it.
- GitHub does not check that the dates of a sub-issue lie within those of its parent.
