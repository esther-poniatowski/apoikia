---
index: "[[docs/procedures/_index]]"
---

# Creating the teams

The procedure makes every access to a repository pass through a team, following the [access model](../concepts/access-model.md). Settings and teams are declared in the specification (`spec.yml`) of the administration repository, reviewed by pull request, and applied with the [apoikia command](../reference/apoikia-cli.md). Therefore, the organization is never changed by hand for what the specification declares.

## 1. Declare the settings

In the specification:

```yaml
settings:
  default_repository_permission: read        # none when unpublished work is sensitive
  members_can_create_public_repositories: true   # see below
  members_can_create_private_repositories: true
  members_can_fork_private_repositories: false
```

Forbidding the creation of public repositories alone requires GitHub Enterprise Cloud. On the other plans, the creation stays open, and the contribution guidelines state the rule: every repository is created private, and becomes public only by decision of the team leader.

Two member privileges are not exposed by the REST API, and are set by hand: Organization settings → Member privileges → *Repository visibility change* and *Repository deletion and transfer*, both reserved to owners.

## 2. Declare the teams

Population teams (`staff`, `phd`, `interns`, `alumni`) are flat, and each member belongs to exactly one of them. In contrast, functional teams (`infra`, `website-maintainers`) combine with them. A team declaring `maintainers` or `members` has its memberships managed: every login it omits is reported for removal.

```yaml
teams:
  - name: staff
    description: Permanent members (PI, researchers, engineers)
    privacy: closed            # visible to all members
    maintainers: [pi-login]
    members: [engineer-login]
  - name: phd
    description: Doctoral students
    privacy: closed
    members: [student-login]
```

Record, for each intern and visitor, the end date of the contract in the administration repository.

## 3. Review and apply

```bash
apoikia validate spec.yml
apoikia plan spec.yml          # differences, without writing
apoikia apply spec.yml         # applies after confirmation, then verifies
```

GitHub adds the account that creates a team as its maintainer. Therefore, after teams are created, the verification lists that account in each team that does not declare it. The command `apoikia apply spec.yml --prune` removes it, together with every other undeclared team or membership listed as `[prune]`.

Logins that are not yet members of the organization receive an invitation.

## 4. Grant access to repositories

Since access to repositories is not declared in the specification yet (see [TODO](../../TODO.md)), it is granted by hand, to teams only. The API names the roles `pull`, `triage`, `push`, `maintain` and `admin`:

```bash
gh api --method PUT /orgs/<org>/teams/proj-x/repos/<org>/<repo> -f permission=push
gh api --method PUT /orgs/<org>/teams/proj-x-maintainers/repos/<org>/<repo> -f permission=maintain
```

External co-authors are invited as outside collaborators on named repositories (repository settings → Collaborators).

Condition of completion (gate G1): `apoikia plan spec.yml` reports no difference, and the access page of each repository lists teams only, apart from outside collaborators.
