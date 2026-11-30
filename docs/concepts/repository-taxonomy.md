---
index: "[[docs/concepts/_index]]"
---

# Repository taxonomy

An organization holds a small number of kinds of repositories. The repositories holding the organization itself (`.github`, `.github-private`) are described in [Organization repositories](organization-repositories.md). Each kind determines the visibility, the holders of rights, and the rules that apply. The kind of a repository is recorded in the custom property `type` (see [Classification](classification.md)).

| Kind | Visibility | Write | Admin |
|---|---|---|---|
| `.github` (organization defaults) | Public | Owners | Owners |
| Administration (`.github-private`) | Private | Members (home page), owners (folder `admin/`) | Owners |
| Tool (shared library or pipeline) | Public | Project team | Maintainers |
| Study (code of a publication) | Private, then public | Authors | First author and PI |
| Experiment (paradigm, stimulus presentation) | Private | Authors | First author |
| Dataset (code and data cards, with the data stored elsewhere) | Depends on the license | Data stewards | Staff |
| Manuscript | Private | Authors | PI |
| Website | Public | Website maintainers | Staff |
| Sandbox (exploratory code) | Private | Creator | Creator |

## Life cycle of a study repository

1. Development: private.
2. Double-blind review: an anonymized copy, served by an anonymization service rather than by a public repository.
3. Acceptance: made public by an owner.
4. Camera-ready version: tagged release, archived with a DOI (for instance on Zenodo).
5. Freeze: the repository is archived (read-only), so that the cited state cannot change.

The custom property `lifecycle` (`active`, `frozen`, `archived`) records the stage.

## Membership criterion

A repository belongs to the organization, rather than to a personal account, when at least one of the following holds: it is produced by funded work of the team, it is cited in a publication or a thesis, another member uses it, or a shared library depends on it. Exploratory personal code stays on personal accounts.

## Data

Large data files do not belong in Git. Therefore, a dataset repository holds the code and the data cards, whereas the payload lives in the storage declared by `data_storage` in the organization specification (institutional server, DVC remote, Hugging Face Hub). Git LFS is excluded by default, since its quotas are low and billed.
