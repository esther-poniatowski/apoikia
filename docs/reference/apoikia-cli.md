---
index: "[[docs/reference/_index]]"
---

# apoikia command

The command `apoikia` compares the specification of an organization (`spec.yml`) with the organization, and applies the differences through the GitHub REST API. It follows the model of declarative tools: `plan` computes the changes without writing to the organization, whereas `apply` executes them after confirmation, then plans again to verify the result.

## Installation

In the conda environment `apoikia`, from the clone of apoikia:

```bash
pip install -e .
```

Authentication is delegated to the GitHub CLI: the command runs `gh api` as the account logged in with `gh auth login`, which must be an owner of the organization. No token is read or stored by apoikia.

## Commands

| Command | Effect |
|---|---|
| `apoikia validate spec.yml` | Checks the file against the schema of the specification (`schemas/spec.schema.json`), and the rules the schema cannot state (team declared twice, login both maintainer and member of a team) |
| `apoikia plan spec.yml` | Lists the differences, without writing |
| `apoikia apply spec.yml` | Lists the differences, asks for confirmation, applies them, then lists what remains |
| `apoikia apply spec.yml --prune` | Also removes what the specification does not declare |
| `apoikia apply spec.yml --yes` | Applies without confirmation (for CI) |

Exit status: 0 when the organization matches the specification at the end of the command, 1 on error, and 2 when differences remain (found by `plan`, declined, or left by `apply` without `--prune`). Therefore, a scheduled `plan` detects changes made by hand in the organization.

## Output

```text
settings
  ~ members_can_fork_private_repositories: true -> false
teams
  + staff: team (closed)
  + staff: ada as maintainer
  - phd: eve (maintainer) not declared  [prune]
4 change(s), of which 1 applied only with --prune
```

`+` creates, `~` updates, `-` removes. A change marked `[prune]` removes an element that the specification omits: it is always reported, and applied only with `--prune`.

## Sections and their semantics

| Section | Managed | Left unchanged |
|---|---|---|
| `settings` | Each key present in the specification | Keys absent from the specification |
| `teams` | Existence of each declared team, its `description` and `privacy` when declared, and its memberships when the team declares `maintainers` or `members` (even as empty lists) | Memberships of a team declaring neither key |

Removals reported as `[prune]`: teams of the organization absent from `teams`, and members of a team absent from its `maintainers` and `members`. In contrast, absent sections (`settings`, `teams`) are not managed at all.

GitHub adds the account that creates a team as its maintainer. Therefore, after a first `apply` creating teams, the next plan reports that account in every team whose memberships are managed and do not declare it. The command `apply --prune` then removes it.

Adding to a team a login that is not a member of the organization sends it an invitation to the organization.

## Sections not yet applied

`actions`, `labels`, custom properties, team access to repositories and rulesets are declared or planned in the schema, but not yet applied by the command (see [TODO](../../TODO.md)).

## Dashboard of the meetings

`apoikia meetings` displays the dashboard of the team meetings, read from an organization GitHub Project. It serves a page on the computer that runs it (`http://127.0.0.1:8765/`), reads the GitHub Project with the sign-in of the GitHub CLI (scope `read:project`), and does not write to GitHub.

| Option | Effect |
|---|---|
| `--config FILE` | Configuration of the dashboard, by default the file `config.toml` of the current folder. The template `team-workspace` renders it as `team-meetings/config.toml` |
| `--demo` | Uses the sample data bundled with the module, without sign-in |
| `--export FILE` | Writes the dashboard into one self-contained HTML file, and exits |
| `--port PORT`, `--no-open` | Port of the page, and no opening of the browser |

The file [meetings-dashboard-demo.html](../../examples/meetings-dashboard-demo.html) is the export of the sample data. It is regenerated with the command `apoikia meetings --demo --export examples/meetings-dashboard-demo.html`.

The dashboard identifies the answers of an issue form by the label of each question, so the labels of the forms of the template `team-workspace` and the module change together.

| Module of the package `apoikia.meetingboard` | Responsibility |
|---|---|
| `cli` | Options, and choice of the source of data |
| `config` | Reading of the configuration |
| `github` | Sign-in, and reading of the GitHub Project through the GraphQL API |
| `model` | Construction of the content of the dashboard from the data of the GitHub Project |
| `providers` | Sources of data: GitHub Project, sample data, and temporary storage of the last reading |
| `web` | Local server and export |
| `page.html` | Page of the dashboard |

## Design

| Module | Responsibility |
|---|---|
| `apoikia.spec` | Load and validate a specification |
| `apoikia.github` | Protocol `GitHubApi`, and its transport `GhCli` through the GitHub CLI |
| `apoikia.sections` | One class per section, returning changes. A section reads the organization, but never writes to it |
| `apoikia.plan` | `Change` (a difference and the requests that remove it), `Plan`, execution |
| `apoikia.cli` | Commands, confirmation, exit status |

A new section is a class with a `key` and a method `plan(spec, api)`, registered in the registry of the sections (`apoikia.sections.SECTIONS`). Tests run against an in-memory organization (`tests/fake_github.py`) implementing the same protocol.
