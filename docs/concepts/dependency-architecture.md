---
index: "[[docs/concepts/_index]]"
---

# Dependency architecture

Research projects depend on shared libraries, never the reverse, and never on each other. The dependency graph is acyclic, and the more stable components (the libraries) sit at its sinks.

## Extraction of a library

Code duplicated in two or three projects is extracted into a tool repository, by a pull request that adds tests and documentation. The maintainers of the library review the extraction, which keeps the assumptions specific to one project out of the shared code.

A library exposes a narrow, documented public interface, whereas its internal modules are marked as such (`_module` in Python, `+internal` in MATLAB). Semantic versioning signals the breaking changes to the projects that consume it.

## Distribution

| Language | Mechanism | Fallback |
|---|---|---|
| Python | Installable package, released on PyPI or installed from a tag (`pip install git+https://github.com/<org>/<lib>@v1.2.0`) | Private package index when confidentiality is required |
| MATLAB | Toolbox (`.mltbx`) attached to a release | `git subtree`, since the detached states of submodules confuse occasional users |

Copies of library code inside projects are excluded: a fix in the library would not reach them.

## Version constraints

- Active projects declare a compatible range (`>=1.2,<2`), so that they receive fixes.
- Study repositories pin exact versions in a lock file: reproducibility of the published results prevails over updates.

## Separate repositories or monorepo

A single repository holding several packages simplifies changes spanning several libraries (one atomic commit, one CI). It becomes cumbersome once the libraries have different maintainers or release rhythms. The choice is recorded as a decision of the organization.

## Personal repositories

A personal repository meeting the membership criterion of the [taxonomy](repository-taxonomy.md) is transferred to the organization. The transfer keeps the history, the issues and the pull requests, and GitHub redirects the former URLs and remotes, as long as no repository with the former name is created at the former location. The commit history and `CITATION.cff` keep the credit of the author, who can keep a fork on a personal account.
