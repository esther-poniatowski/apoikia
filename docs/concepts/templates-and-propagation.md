---
index: "[[docs/concepts/_index]]"
---

# Templates and propagation

Conventions reach repositories by construction rather than by review: a repository generated from a template conforms from its first commit. The difficulty lies in propagating later changes of the conventions to repositories that already exist.

## Snapshot and update

A GitHub template repository ("Use this template") copies a snapshot: later changes of the template never reach the derived repositories. In contrast, Copier records the source commit of each rendering in the file of the answers (`.copier-answers.yml`), and `copier update` merges the changes of the template into the rendered copy by a three-way merge, keeping the changes made in the copy (see [Distribution channels](distribution-channels.md)).

## Thin templates, central logic

Propagation is reduced to a minimum by keeping logic out of the templates:

- CI pipelines are reusable workflows held in apoikia, called in place with a pinned reference. A template contains a few lines calling them. Therefore, a change of pipeline reaches a repository when it moves its reference.
- Community health files (contribution guidelines, issue forms, pull request template) are inherited from the `.github` repository of the organization by every repository that lacks its own, and are not copied into templates.

## Decomposition of the templates

Member repositories vary along two independent axes: the language (Python, MATLAB) and the kind (tool, study). The variants are produced from one template by Copier questions, rather than maintained as four diverging copies:

| Layer | Content |
|---|---|
| Common | `README.md` with a reproduction section, `LICENSE`, `CITATION.cff`, `.gitignore`, `.gitattributes`, `pre-commit` configuration |
| Python | `pyproject.toml` and lock file, `src/` layout, `ruff`, type checker, `pytest`, `nbstripout` |
| MATLAB | `+package` namespaces, MATLAB project file, `buildfile.m`, `matlab.unittest` tests, Code Analyzer or MISS_HIT, `.mat`, `.slx` and `.mlx` marked binary, `*.asv` ignored |
| Tool | Semantic versioning, `CHANGELOG.md`, release workflow, `CODEOWNERS` |
| Study | Configuration files rather than hard-coded parameters, one entry point per table and figure, mapping from the results of the article to commands, archive metadata |

Library code in MATLAB is written in `.m` files: `.mlx` files are compressed XML, and their changes cannot be reviewed as text.
