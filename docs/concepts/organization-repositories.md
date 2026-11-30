---
index: "[[docs/concepts/_index]]"
---

# Organization repositories

Two repositories hold the organization itself rather than research code. Their names are fixed by GitHub, which reads files at defined paths in them. Each serves one audience on GitHub, and content goes to the repository of its audience.

| | `.github` | `.github-private` |
|---|---|---|
| Visibility | Public (required) | Private (required) |
| Audience | Everyone | Members |
| Read by GitHub | `profile/README.md` (public profile), community health files inherited by every repository lacking its own (`CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, issue forms, pull request template), `workflow-templates/` | `profile/README.md` (home page of the organization, shown to its members only) |
| Content | Public presentation and default contribution rules | `profile/README.md`: entry point of the members, which directs them to the repositories, the GitHub Projects and the guides that they use. `admin/`: `spec.yml`, decisions with their rationale, plans, renewal dates |
| Written by | Owners, through reviewed pull requests | Owners, through reviewed pull requests |
| Produced by | Rendered from apoikia (`github` template) | Rendered from apoikia (`github-private` template), after which the home page belongs to the organization |

## Rules

- **Audience decides location**: a text addressed to external people goes to the repository `.github`, whereas a text addressed to members only, and the administration of the organization, go to the repository `.github-private`.
- **One entry point for the members**: the home page of the repository `.github-private` is the only page that a member reaches by default. It names each place that the members use (planning repository, GitHub Projects, discussions, guides, contribution rules), and states the purpose of each repository that does not hold research code. The member view of the organization pins only the few repositories common to all, not the research repositories, whose number grows.
- **One repository for the administration**: the administration lives in the folder `admin/` of the repository `.github-private`, and not in a repository of its own. Since GitHub displays only the home page (`profile/README.md`), the administration stays out of that page. Moreover, with the base permission set to Read, every member reads every private repository, so a separate repository would not hide its content. A separate administration repository was first prescribed, to keep two concerns apart. However, it added a repository reserved to the owners, which the members met without purpose, and left the organization without entry point.
- **No secret in a file**: for the same reason, credentials live in the secrets of GitHub Actions or of the GitHub App, never in a file.

## Repositories declared in the specification

The key `repositories` of the specification (`spec.yml`) lists only the repositories whose content or configuration apoikia owns: the organization repositories above, and the repositories rendered from an apoikia template (for instance `team-workspace`). Research repositories are not listed: members create them, so an exhaustive list would drift as soon as a repository is created, and would duplicate the record that GitHub keeps. Their administrative facts are custom properties set on each repository ([Classification](classification.md)), which rulesets target, and the inventory is read from GitHub (`gh repo list`, or the values of the custom properties).

Therefore, a repository absent from the key `repositories` is the normal case, not a difference: the command never reports it, and never deletes a repository, even with `--prune`.

## Naming of `spec.yml`

The application [safe-settings](https://github.com/github-community-projects/safe-settings) follows a similar pattern: a central repository, named `admin` by default and set by `ADMIN_REPO`, holds a settings file (`.github/settings.yml`, set by `CONFIG_PATH` and `SETTINGS_FILE_PATH`), applied to the repositories of the organization, with per-repository files (`.github/repos/`) and per-group files (`.github/suborgs/`). apoikia keeps distinct names, because the two files differ in schema and scope:

| | `spec.yml` (apoikia) | `.github/settings.yml` (safe-settings) |
|---|---|---|
| Scope | The organization: Copier answers, organization settings (base permission, member privileges, Actions policy), teams, labels | Repositories: repository settings, labels, teams and collaborators per repository, branch protections, rulesets, custom properties |
| Consumers | Copier, apoikia script | safe-settings application, hosted by the organization |

The file is named after its role: a *specification* states the desired state of the organization, which the apoikia script makes the actual state match, together with the policies rendered into the contribution guidelines. The term *profile* is reserved to the profile READMEs that GitHub renders from the repositories `.github` and `.github-private`. Naming the file `settings.yml` would suggest a compatibility that does not exist, and an installed safe-settings application would try to apply a file of another schema. The two can coexist in the same repository: `admin/spec.yml` for apoikia, `.github/settings.yml` for safe-settings, with `ADMIN_REPO=.github-private`. Whether safe-settings applies the repository-level settings, instead of the apoikia script, is an open decision (see [TODO](../../TODO.md)).

Sources: [Customizing the profile of an organization](https://docs.github.com/en/organizations/collaborating-with-groups-in-organizations/customizing-your-organizations-profile), [member-only README (changelog)](https://github.blog/changelog/2022-04-20-organization-profile-updates-member-only-readmes-and-pinned-private-repositories/), [Creating a default community health file](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file), [safe-settings](https://github.com/github-community-projects/safe-settings).
