# apoikia

Generic materials for administering GitHub organizations: templates, reusable workflows, and the schema of the values that differ from one organization to the next. Each organization derives its own instances from apoikia and keeps its specific values in its own private repository.

## Distribution to an organization

An artifact of apoikia reaches an organization through one of three channels, fixed by GitHub for each kind of artifact:

| Channel | Artifacts | Location in apoikia |
|---|---|---|
| Called in place | Reusable workflows | `.github/workflows/` |
| Rendered into a repository of the organization | `.github` repository: profile, contribution guidelines, commit message template, issue forms, workflow templates. Planning repository: issue forms, guides and configuration of the meetings, of the project tracking and of the discussions | `copier.yml`, `templates/` |
| Applied through the GitHub API | Settings, Actions policy, teams, labels | `schemas/spec.schema.json`, command `apoikia` (`src/apoikia/`) |

The [channels](docs/concepts/distribution-channels.md) note states why each artifact takes its channel, and the [adoption procedure](docs/procedures/adopt-an-organization.md) derives the instances of a new organization.

## Documentation

The [documentation](docs/_index.md) separates three concerns:

| Section | Content | Entry points |
|---|---|---|
| [Concepts](docs/concepts/_index.md) | Principles of administration and their rationale | [Organization repositories](docs/concepts/organization-repositories.md), [Access model](docs/concepts/access-model.md), [Repository taxonomy](docs/concepts/repository-taxonomy.md), [Classification](docs/concepts/classification.md), [Policy enforcement](docs/concepts/policy-enforcement.md), [Templates and propagation](docs/concepts/templates-and-propagation.md), [Dependency architecture](docs/concepts/dependency-architecture.md), [Distribution channels](docs/concepts/distribution-channels.md) |
| [Procedures](docs/procedures/_index.md) | Steps that set up and operate an organization | [Setting up an organization](docs/procedures/set-up-an-organization.md), then the procedure of each phase |
| [Reference](docs/reference/_index.md) | Commands of apoikia, and external facts on which the procedures rely | [apoikia command](docs/reference/apoikia-cli.md), [GitHub REST API](docs/reference/github-rest-api.md) |

## Layout

```text
.
├── .github/workflows/      # reusable workflows, called by the repositories of each organization
├── copier.yml              # questions shared by every template; selects the template to render
├── pyproject.toml          # package of the command `apoikia`
├── environment.yml         # conda environment: Copier, check-jsonschema, the command and its tools
├── src/apoikia/            # command applying a specification through the GitHub API
│   └── meetingboard/       # dashboard of the team meetings (`apoikia meetings`)
├── tests/                  # tests of the command, against an in-memory organization
├── templates/              # one folder per repository rendered; `.github` is rendered from `github`
│   ├── github/         # public `.github` repository of an organization
│   ├── github-private/        # private `.github-private` repository: member home page, administration
│   └── team-workspace/     # private `team-workspace` repository: meetings, project tracking, discussions
├── schemas/
│   └── spec.schema.json     # values specific to one organization
├── examples/
│   ├── spec.example.yml     # organization specification validated by the schema
│   └── meetings-dashboard-demo.html   # dashboard of the meetings with sample data
├── docs/
│   ├── concepts/           # principles and their rationale
│   ├── procedures/         # ordered steps, each ending with a verifiable condition
│   ├── reference/          # external facts (GitHub API), with their sources
│   ├── _decisions/         # choices, with their options and their assessment
│   └── _audits/            # assessments against external references
└── TODO.md                 # planned components
```

## Requirements

Rendering, validation and the command run in the conda environment `apoikia`, created from the clone with the command `conda env create -f environment.yml`. The environment provides Python 3.12, [Copier](https://copier.readthedocs.io/) (9.4 or later), [check-jsonschema](https://check-jsonschema.readthedocs.io/), and the command `apoikia` installed from the clone with its development tools (`pytest`, `ruff`). The command uses the [GitHub CLI](https://cli.github.com/) (`gh`) for authentication, which is installed apart.
