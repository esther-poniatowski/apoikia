---
index: "[[docs/procedures/_index]]"
---

# Publishing a study

The procedure takes a study repository from private development to an archived, citable state, following the life cycle of the [taxonomy](../concepts/repository-taxonomy.md). The decisions of the organization (when a study becomes public, which archive issues the DOI) are declared in `publication_policy` and `release_archive` of `spec.yml`.

1. **Submission**: freeze the dependencies in the lock file; verify that every table and figure regenerates from a documented command.
2. **Double-blind review**: provide an anonymized copy through an anonymization service; the repository stays private.
3. **Acceptance**: an owner makes the repository public.
4. **Camera-ready version**: complete `CITATION.cff` with the article as preferred citation; tag the version (`v1.0.0`) and create a release; the archive integration (for instance Zenodo) issues the DOI.
5. **Freeze**: set `lifecycle` to `archived`, then archive the repository (settings → Archive this repository).

Later corrections go into a new release, with its own DOI, after unarchiving; the cited version stays unchanged.
