---
index: "[[docs/procedures/_index]]"
---

# Setting up an organization

The setup runs in eleven phases over about ten weeks, ordered so that every phase relies only on decisions and artifacts produced by earlier ones. Policy is decided before it is configured, configured before it is automated, and automated before members migrate their repositories. Each phase closes with a gate: a condition that can be verified.

Governing principles:

- **Least privilege through indirection**: rights flow from teams to repositories, never to individuals ([Access model](../concepts/access-model.md)).
- **Restrictive defaults, explicit exceptions**: every exception is recorded and reviewable.
- **Conformance by construction**: templates, reusable workflows and rulesets make the compliant path the easiest one ([Templates and propagation](../concepts/templates-and-propagation.md)).
- **Policy decoupled from naming**: rulesets target custom properties, not name patterns ([Classification](../concepts/classification.md)).
- **Reproducibility and persistence**: every cited result maps to a tagged, archived state with a DOI ([Repository taxonomy](../concepts/repository-taxonomy.md)).

## Phase 0 — Decisions (week 1)

Phase 0 produces the decisions of the organization, recorded in the specification (`spec.yml`) of the administration repository. No setting is changed before the PI approves them, since every later phase implements one of them.

- [ ] **Plan**: obtain GitHub Team through the GitHub Education verification of an owner ([Obtaining the academic plan](obtain-the-academic-plan.md)). Then check whether the institution operates a GitHub Enterprise account (needed only for SAML SSO and custom repository roles).
- [ ] **Owners**: designate two or three owners (PI and one or two permanent members).
- [ ] **Licenses and intellectual property**: confirm with the technology transfer office who owns the code produced by employees and doctoral students. Then fix the default licenses (`license_policy`) and the exceptions imposed by industrial contracts or funders.
- [ ] **Naming**: recommend lowercase names with words separated by hyphens. The kind of a repository is recorded by the property `type`, not by a prefix of its name, since a fork keeps the name of its source ([Classification](../concepts/classification.md)).
- [ ] **Custom properties**: names, allowed values and their definitions, defaults, editors ([Defining the classification](define-the-classification.md), steps 1 and 2).
- [ ] **Topic vocabulary**: 15 to 30 canonical terms in `topics` ([Defining the classification](define-the-classification.md), step 3).
- [ ] **Publication policy**: who makes a repository public, and when (`publication_policy`, `release_archive`).
- [ ] **Data policy**: storage of large data (`data_storage`), with Git LFS excluded by default.
- [ ] **Contacts**: `admin_name`, `admin_email`, `maintainer`, `external_contributions_policy`.

**Gate G0**: `spec.yml` validates against the schema, and the PI has approved its decisions.

## Phase 1 — Identity, teams and base permission (week 2)

Phase 1 makes every access to a repository pass through a team ([Creating the teams](create-the-teams.md)).

- [ ] Set the base permission to Read (No permission if unpublished work is sensitive).
- [ ] Restrict member privileges: deletion, transfer and change of visibility reserved to owners, and forking of private repositories disabled. Below GitHub Enterprise Cloud, the creation of public repositories cannot be forbidden alone. Therefore, the contribution guidelines state that every repository is created private.
- [ ] Create the population teams `staff`, `phd`, `interns`, `alumni`, flat, each member in exactly one.
- [ ] Create one team `proj-<name>` per project, with a child team `proj-<name>-maintainers`.
- [ ] Create the functional teams `website-maintainers` and `infra`.
- [ ] Grant repository access to teams only, whereas external co-authors are invited as outside collaborators on named repositories.
- [ ] Record the end date of each intern and visitor.

| Population | Default role on project repositories | Notes |
|---|---|---|
| Owners | Admin (implicit) | Two or three people |
| Staff | Maintain | Admin on the repositories they lead |
| PhD students | Write | Admin on their sandboxes only |
| Interns | Write on assigned repositories | Time-limited |
| Outside collaborators | Write on named repositories | No inherited access |
| Alumni | Read, or removal | Reviewed each semester |

**Gate G1**: no repository grants access to an individual member outside a team, except outside collaborators.

## Phase 2 — Security baseline (week 2)

Phase 2 closes the leak and supply-chain vectors before any repository migrates, since a migration imports the secrets already present in the histories ([Policy enforcement](../concepts/policy-enforcement.md)).

- [ ] Require two-factor authentication for members and outside collaborators.
- [ ] Enable secret scanning with push protection, and Dependabot alerts, on current and future repositories.
- [ ] Restrict classic personal access tokens, and require approval of fine-grained tokens by an owner.
- [ ] Require approval of third-party OAuth applications and GitHub Apps by an owner.
- [ ] Actions policy (key `actions` of the specification): GitHub-owned and listed actions only, including the pattern of apoikia, SHA pinning of third-party actions, and `GITHUB_TOKEN` read-only by default.
- [ ] Self-hosted runners: a runner group restricted to private repositories.
- [ ] Spending limits of Actions and Codespaces set to zero or to an explicit budget.

**Gate G2**: a test push containing a dummy token is blocked by push protection.

## Phase 3 — The `.github` repository (weeks 3 to 4)

Phase 3 creates the single point of definition of the defaults of the organization, rendered from apoikia ([Adopting an organization](adopt-an-organization.md)).

- [ ] Render the `github` template: profile, contribution guidelines, commit message template, issue forms, pull request template, workflow templates.
- [ ] Review the TODO comments left by the empty keys of the specification, and fill the keys.
- [ ] Allow the reusable workflows of apoikia in the Actions policy.
- [ ] Protect the default branch of the repository `.github`: pull request and review by an owner, since a change propagates to every repository.

**Gate G3**: a test repository calling the reusable workflow at the pinned reference passes, and shows the inherited issue forms.

## Phase 4 — Templates of member repositories (weeks 3 to 4, in parallel with phase 3)

Phase 4 adds the language and kind layers to the common base, as Copier questions rather than diverging copies ([Templates and propagation](../concepts/templates-and-propagation.md)).

- [ ] Audit the common layer: `README.md` with a reproduction section, `LICENSE`, `CITATION.cff`, `.gitignore`, `.gitattributes`, `pre-commit`. Then remove the files that the repository `.github` already provides, and replace inline CI by calls to the reusable workflows.
- [ ] Python layer: `pyproject.toml` and lock file, `src/` layout, `ruff`, type checker, `pytest`, `nbstripout`.
- [ ] MATLAB layer: `+package` namespaces, MATLAB project file, `buildfile.m`, `matlab.unittest`, Code Analyzer or MISS_HIT, binary attributes for the files `.mat`, `.slx`, `.mlx`.
- [ ] Tool layer: semantic versioning, `CHANGELOG.md`, release workflow, `CODEOWNERS`.
- [ ] Study layer: configuration files, one entry point per table and figure, mapping from the results of the article to commands, archive metadata.
- [ ] Verify the MATLAB licensing terms for CI on private repositories.

**Gate G4**: one repository generated per variant (four in total) passes CI without manual edit.

## Phase 5 — Custom properties, topics and rulesets (week 5)

Phase 5 binds policy to classification: a repository acquires its rules by declaring its kind ([Defining the classification](define-the-classification.md), steps 5 and 6).

- [ ] Create the property definitions, with `require_explicit_values` and `values_editable_by: org_actors` for `type` and `lifecycle`.
- [ ] Set the values on every existing repository, until none remains `unclassified`.
- [ ] Set the topics of every repository from the vocabulary.
- [ ] Create the rulesets targeted by properties: `type = tool` (pull request, review by code owners, status checks, no force push, no deletion), `type = study` (no force push, no deletion, protected release tags), `type = website` (pull request, build check), `type = meta` (review by an owner), all repositories (`v*` tags protected).
- [ ] Run each ruleset in evaluate mode where available, inspect its insights for two weeks, then activate it.

**Gate G5**: every repository holds every required property, and no ruleset in evaluation reports an unexpected violation.

## Phase 6 — Shared libraries (weeks 5 to 7)

Phase 6 precedes the migration, so that migrated projects consume libraries instead of carrying copies of common code ([Dependency architecture](../concepts/dependency-architecture.md)).

- [ ] Inventory the code duplicated across projects.
- [ ] Select one or two candidates per language (code duplicated in two or three projects).
- [ ] Create the `tool-` repositories from the tool variant, with a narrow public interface.
- [ ] Distribute them: Python packages from tags or PyPI, and MATLAB toolboxes attached to releases.
- [ ] Fix the version policy: compatible ranges for active projects, exact pins for studies.
- [ ] Name at least two maintainers per library in `CODEOWNERS`.
- [ ] Decide between separate repositories and a monorepo, and record the decision.

**Gate G6**: one library released at `v0.1.0` and consumed by two projects as a package, not as a copy.

## Phase 7 — Migration of personal repositories (weeks 6 to 8)

Phase 7 transfers the repositories meeting the membership criterion ([Migrating a personal repository](migrate-a-personal-repository.md)).

- [ ] Collect from each member the list of candidate repositories, with kind and intended visibility.
- [ ] Clean each repository before transfer: secrets, large binaries, license.
- [ ] Transfer in order: repositories used by others, then published studies, then ongoing theses.
- [ ] Conform each repository: properties, topics, team access, mandatory files, library dependencies.
- [ ] Freeze the published studies: tag, release, DOI, archive.

**Gate G7**: every repository meeting the criterion lives in the organization and passes the compliance check.

## Phase 8 — Website (weeks 6 to 8, in parallel with phase 7)

Phase 8 turns the website into a static site generated from versioned data ([Migrating the website](migrate-the-website.md)).

- [ ] Assess the dynamic features of the current site.
- [ ] Choose the generator (Hugo, Jekyll, Quarto).
- [ ] Model publications, members and projects as data files.
- [ ] Migrate the pages, keeping or redirecting the URLs.
- [ ] Set up build and link check in CI, and deployment to the existing domain.
- [ ] Make `website-maintainers` the code owners.

**Gate G8**: the domain serves the new site, every former URL resolves, and one profile has been updated through a reviewed pull request.

## Phase 9 — Organization as code (weeks 8 to 10)

Phase 9 makes the specification the single source of the configuration built by hand in phases 1 to 5. From then on, permissions change only through reviewed pull requests on the administration repository.

- [ ] Extend the specification to the properties, team nesting and access, and rulesets (see [TODO](../../TODO.md)).
- [ ] Run the apoikia script in report mode against the organization, and complete the specification until the report lists zero changes.
- [ ] Run the script in CI of the administration repository: report on every pull request, apply on merge, authenticated by a GitHub App with minimal permissions rather than a personal token.
- [ ] Schedule the expiry of memberships, and a weekly report of manual changes (drift).

**Gate G9**: the report lists zero changes, and one membership change has been completed through a pull request.

## Phase 10 — Operation (from week 10)

After the setup, administration reduces to recurrent procedures.

- [ ] Arrivals and departures: [Onboarding and offboarding](onboard-and-offboard.md).
- [ ] Publications: [Publishing a study](publish-a-study.md).
- [ ] Semester review: access of each team, removal of expired members, archival of repositories inactive for twelve months, export of the audit log, Dependabot and secret scanning backlog, update of the references of apoikia and `copier update`.
- [ ] Long-term preservation: DOI for every cited repository, and archival in Software Heritage for the main libraries.

## Dependencies

- Phases 1 and 2 require the decisions of phase 0.
- Phase 4 requires phase 3: templates call the reusable workflows instead of embedding CI.
- Phase 5 requires phase 4: the defaults of the properties and the rulesets are validated on generated repositories.
- Phase 7 requires phases 2, 5 and a first library of phase 6: migrated repositories are scanned, classified and connected to the libraries on arrival.
- Phase 9 requires phases 1 to 5: the configuration is imported once stable, rather than designed in code from scratch.

The critical path runs through phases 0, 1, 3 and 4, 5, 6, 7, 9, whereas the website (phase 8) is the only workstream that can slip without delaying the others.

## Risks

| Risk | Effect | Mitigation |
|---|---|---|
| Members keep working on personal accounts | Fragmented code, loss at departure | Membership criterion approved by the PI, and migration in short sessions with each member |
| Secrets in migrated histories | Credential leak once public | Push protection active before migration, and scan of the history before transfer |
| Rulesets too restrictive | Friction, work moving outside the organization | Lighter rules for studies, and evaluation before activation |
| Template drift | Diverging conventions | `copier update`, and versioned reusable workflows |
| Lapse of the academic plan | Loss of rulesets and Pages on private repositories | Renewal date recorded in the administration repository, with an owner responsible for it |
| MATLAB CI on private repositories | MATLAB pipelines blocked | Licensing terms verified in phase 4, before the template is published |
| Intellectual property constraints from industrial partners | Repositories that cannot be published | Clarified in phase 0, then tracked through the `funding` property |
| Unavailable owner | Administrative deadlock | Two or three owners, and configuration reproducible from the specification |
