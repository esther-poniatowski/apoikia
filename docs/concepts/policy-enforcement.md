---
index: "[[docs/concepts/_index]]"
---

# Policy enforcement

Rules apply to repositories through organization **rulesets** and through a **security baseline** set at the level of the organization. Both are restrictive by default, and every exception is recorded.

## Rulesets targeted by properties

An organization ruleset targets repositories either by name pattern or by custom property. Targeting by property decouples the policy from the naming: a repository acquires its rules by declaring its kind, not by matching a regular expression or by being listed in the ruleset.

| Target | Rules on the default branch |
|---|---|
| `type = tool` | Pull request required, one approval from code owners, required status checks, no force push, no deletion, and commit message convention checked in CI |
| `type = study` | No force push, no deletion, and release tags protected |
| `type = website` | Pull request required, build check |
| `type = meta` | Review by an owner required |
| All repositories | Tags matching `v*` protected against deletion |

The rules for studies are lighter than for tools: mandatory review of single-author research code costs more than it returns. Where the plan offers the *evaluate* mode, a new ruleset runs in that mode first, and becomes active once its insights show no unexpected violation.

Rulesets on private repositories require a paid plan (GitHub Team, free for academic research groups through GitHub Education).

## Security baseline

- Two-factor authentication required for members and outside collaborators.
- Secret scanning with push protection, and Dependabot alerts, enabled on every repository. Since notebooks embedding tokens are a recurrent leak vector, the hook `nbstripout` in `pre-commit` removes outputs from notebooks.
- Classic personal access tokens restricted, and fine-grained tokens subject to approval by an owner.
- Third-party OAuth applications and GitHub Apps subject to approval by an owner.
- Actions: only GitHub-owned, verified or explicitly listed actions (`actions` in the organization specification), third-party actions pinned by commit SHA, and default `GITHUB_TOKEN` permissions read-only.
- Self-hosted runners (for instance on a GPU cluster): a runner group restricted to private repositories, since a pull request from a fork of a public repository executes arbitrary code on the runner.

The baseline is set before any repository is migrated, since a migration imports the secrets already present in the histories.
