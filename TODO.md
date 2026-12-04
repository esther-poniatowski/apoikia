# TODO

Planned components of apoikia, in six phases ordered by dependency: each phase relies only on what earlier phases produce, and closes with a gate that can be verified. Each phase names the phase of [Setting up an organization](docs/procedures/set-up-an-organization.md) that it unblocks.

## Phase 1 — Publication

apoikia becomes usable by organizations other than its owner: licensed, public, and referenced by a fixed version.

- [ ] Choose the license of code and templates (for example MIT).
- [ ] Choose the license of slides and documents (for example CC BY 4.0).
- [ ] Tag a first release.
- [ ] Pin `apoikia_ref` to that tag in `examples/spec.example.yml`, instead of `main`.

**Gate**: a repository of another account calls the reusable Python workflow at the tag, and passes.

Unblocks: setup phase 3 (the `.github` repository pins a released version).

## Phase 2 — Organization specification

`schemas/spec.schema.json` declares every decision of setup phases 0 to 5, so that `spec.yml` becomes the single source of the configuration.

- [ ] Declare the custom properties under a key `properties`, whose items mirror the definition of the REST API: `property_name`, `value_type`, `allowed_values`, `required`, `default_value`, `require_explicit_values`, `values_editable_by`, `description` (see [Classification](docs/concepts/classification.md)).
- [ ] Extend the items of `teams` with `parent` (nesting) and `repositories` (name and role among `pull`, `triage`, `push`, `maintain`, `admin`) (see [Access model](docs/concepts/access-model.md)).
- [ ] Record an end date for time-limited members: either items of `members` as objects (`login`, `expires`), or a separate list of expiries.
- [ ] Declare the rulesets, targeted by custom properties (see [Policy enforcement](docs/concepts/policy-enforcement.md)).
- [ ] Declare the security baseline (secret scanning with push protection, Dependabot alerts) as a code security configuration.
- [ ] Check which member privileges the REST API exposes besides creation and forking (deletion and transfer of repositories, change of visibility); document the others as manual steps in [Creating the teams](docs/procedures/create-the-teams.md).
- [ ] Replace the teams `admins` and `members` of `examples/spec.example.yml` with population, project and functional teams.

**Gate**: `examples/spec.example.yml` validates against the schema, and declares every setting listed in setup phases 1, 2 and 5.

Unblocks: setup phases 0 and 1 (decisions recorded in a validated `spec.yml`).

## Phase 3 — Continuous integration of apoikia

Every change of apoikia is checked before it reaches an organization.

- [ ] Validate `examples/spec.example.yml` against the schema in CI.
- [ ] Render every template in CI from the example specification, and fail on rendering errors.
- [ ] Run the tests and the linter of the command `apoikia` in CI (a workflow of its own, since `python-ci.yml` is only callable).

**Gate**: a pull request breaking the schema or a template fails in CI.

Unblocks: phases 4 and 5 (templates and workflows evolve under test).

## Phase 4 — Reusable workflows

The CI of member repositories is defined once in apoikia and called in place (see [Distribution channels](docs/concepts/distribution-channels.md)).

- [ ] Conda variant of the reusable Python workflow, for repositories declaring `environment.yml`.
- [ ] Reusable MATLAB workflow (`setup-matlab`, `buildtool` tasks), after verification of the licensing terms for private repositories.
- [ ] Pin the actions used by the reusable workflows (`actions/checkout`, `actions/setup-python`) to full-length commit SHAs, so that organizations can enable the policy requiring SHA pinning, which also covers GitHub-owned actions.
- [ ] Reusable release workflow: tag, release, and verification of the archive metadata (`CITATION.cff`).
- [ ] Release a new version of apoikia including them.

**Gate**: one test repository per workflow passes at the released version.

Unblocks: setup phase 4 (templates call these workflows instead of embedding CI).

## Phase 5 — Templates

The repositories of an organization are rendered from apoikia rather than written by hand (see [Templates and propagation](docs/concepts/templates-and-propagation.md)).

- [ ] Replace the naming TODO of `CONTRIBUTING.md.jinja` by a recommendation (lowercase, hyphen-separated; a fork keeps the name of its source), with no type prefix: an organization whose research repositories are forks of personal repositories cannot impose one, so the kind is carried by the custom property `type` alone.
- [ ] In the template `github`, make the forms *Task* and *Bug* set an issue type (`type: Task`, `type: Bug`) instead of the labels `task` and `bug`, as the form *Goal* does; then remove from the description of the key `labels` in the schema the mention that it must include them, so that an organization may choose its labels freely.
- [ ] Decide whether the templates of member repositories share `copier.yml` with the organization templates, whose questions differ, or live in a separate repository.
- [ ] Templates of member repositories, with Copier questions for the language (Python, MATLAB) and the kind (tool, study).
- [ ] Include a `gitleaks` hook in the `pre-commit` configuration of every member template: on the Free and Team plans, push protection does not cover private repositories.
- [x] `github-private`: member home page of `.github-private`.
- [ ] `github-private`: skeleton of the folder `admin/` (`spec.yml`, plans, decisions, CI running the scripts of phase 6).
- [x] `team-workspace`: issue forms and guides of the meetings, of the project tracking and of the discussions, rendered into the private planning repository of an organization (see [Planning](#planning)).

**Gate**: one repository rendered per template and variant passes CI without manual edit.

Unblocks: setup phases 4 and 7 (member repositories generated or conformed from templates).

## Phase 6 — Scripts

`spec.yml` is applied to an organization through the GitHub API, so that permissions change only through reviewed pull requests (see [GitHub REST API](docs/reference/github-rest-api.md)).

- [ ] Decide whether the application safe-settings applies the repository-level settings (labels, rulesets, branch protections, custom property values) from `.github-private/.github/settings.yml`, leaving to the apoikia script the organization-level settings it does not cover (base permission, member privileges, Actions policy); safe-settings requires hosting a GitHub App (see [Organization repositories](docs/concepts/organization-repositories.md)).
- [x] Command `apoikia` with `validate`, `plan` (report mode, exit status 2 on drift) and `apply` (confirmation, `--prune`, verification after application); see [apoikia command](docs/reference/apoikia-cli.md).
- [x] Apply `settings` and `teams` (attributes and memberships).
- [ ] Apply `actions`, `labels`, custom properties, team nesting and repository access, and rulesets, as sections of the command.
- [ ] Apply `repositories` (existence and visibility of the declared repositories only): an undeclared repository is never reported nor deleted, even with `--prune`, since the list is deliberately partial (see [Organization repositories](docs/concepts/organization-repositories.md)).
- [ ] Compliance check of the repositories: mandatory files present, required properties set and not `unclassified`, topics within the vocabulary of `topics`.
- [ ] Expiry of memberships: report or remove the members whose end date has passed.
- [ ] Authenticate through a GitHub App with minimal permissions rather than a personal token.

**Gate**: on a test organization, the report mode shows no difference after one application, and a change of `spec.yml` merged by pull request is applied.

Unblocks: setup phases 5, 7 and 9 (properties set by script, compliance check, organization as code).

## Planning

The planning of a team (meetings, project tracking, discussions) is provided by the template `team-workspace` and by the command `apoikia meetings` (module `apoikia.meetingboard`). Its principles are stated in [Planning objects](docs/concepts/planning-objects.md) and [Member documentation](docs/concepts/member-documentation.md), its setup in [Setting up the planning of a team](docs/procedures/set-up-the-planning.md), and the facts on which it relies in [GitHub issues and Projects](docs/reference/github-planning.md). The state of each organization is recorded in its own administration repository, not here.

- [x] Template `team-workspace`: issue forms, guides, README of the repository and of each GitHub Project, configuration of the dashboard, rendered from the key `team_workspace` of the specification.
- [x] Dashboard as a module of the package, with its sample data and its tests.
- [ ] Split the [decisions](docs/_decisions/_index.md) and the [audits](docs/_audits/_index.md) written for the first organization: the generic rationale stays here, the facts of that organization move to its administration repository.
- [ ] Replace the examples of the guides that belong to one research field (title of a track, keywords) with neutral ones, or with variables.
- [ ] Template GitHub Project, copied into each organization with `gh project copy`, so that fields, states and views are not configured by hand.
- [ ] Verify the entries marked "Open" in [GitHub issues and Projects](docs/reference/github-planning.md) at the first use with real entries.
- [ ] Render the template `team-workspace` from the example specification in CI (phase 3).
- [ ] Read the GitHub Project through one transport: the dashboard uses its own HTTP client, and the other commands the GitHub CLI.
- [ ] Decide the criterion on which a team reviews its meeting process, since the dashboard no longer produces a time summary.

## Training

Independent of the phases above.

- [ ] Move the presentations on programming practices from techne; the Overleaf presentation needs the agreement of its co-author before publication.
