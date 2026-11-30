---
index: "[[docs/concepts/_index]]"
---

# Access model

Rights flow from teams to repositories, never from individuals to repositories. Two orthogonal notions compose every access: a **team** defines a population (who), a **repository role** defines a set of permissions (what). An access is a mapping from a pair (team, repository) to a role.

## Repository roles

GitHub defines five built-in roles, in increasing order of permissions: Read, Triage, Write, Maintain, Admin. In the REST API, Read and Write are named `pull` and `push`.

Custom repository roles (a built-in role extended with fine-grained permissions) require GitHub Enterprise Cloud. A research team rarely needs them: the built-in roles combined with teams cover the usual cases.

The base permission of the organization (`settings.default_repository_permission` in the organization specification) grants a role on every repository to every member. It is set to `read`, or to `none` when unpublished work is sensitive, so that any write access passes through a team.

## Kinds of teams

| Kind | Examples | Membership | Function |
|---|---|---|---|
| Population | `staff`, `phd`, `interns`, `alumni` | Each member in exactly one | Audit, offboarding, organization-wide defaults |
| Project | `proj-<name>`, `proj-<name>-maintainers` | Members working on the project | Write and Maintain access to the repositories of the project |
| Functional | `website-maintainers`, `infra` | By responsibility | Ownership of transversal repositories |

Population teams carry little or no access to repositories: they answer the question "who is this person", for instance to list the interns whose contract ends this month. Access to repositories comes from project and functional teams.

## Nesting

A child team inherits every repository permission of its parent. Two rules follow:

- `proj-<name>-maintainers` is nested under `proj-<name>`: the child inherits Write on the repositories of the project, and receives Maintain in addition.
- Population teams stay flat: nesting `phd` under `staff` would grant doctoral students every access granted to staff.

## Team maintainers and repository maintainers

A *team maintainer* manages the membership of a team, whereas the repository role *Maintain* manages a repository. The two notions are unrelated. Membership stays under the control of the owners until it is managed through pull requests on the organization specification.

## Owners and outside collaborators

- Owners: two or three permanent members. Indeed, a single owner is a single point of failure, whereas more than three owners dilute the responsibility.
- Outside collaborators: external co-authors receive access to named repositories only, and does not inherit from the organization.
- Departure: a member leaving the team moves to `alumni` (Read) or becomes an outside collaborator, after the transfer of the repositories created on a personal account.
