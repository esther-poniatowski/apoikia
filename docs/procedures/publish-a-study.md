---
index: "[[docs/procedures/_index]]"
---

# Publishing a study

The procedure takes a study repository from private development to an archived, citable state, following the life cycle of the [taxonomy](../concepts/repository-taxonomy.md). The decisions of the organization (when a study becomes public, which archive issues the DOI) are declared in the keys `publication_policy` and `release_archive` of the specification (`spec.yml`).

1. **Submission**: freeze the dependencies in the lock file, then verify that every table and figure regenerates from a documented command.
2. **Double-blind review**: provide an anonymized copy through an anonymization service, so that the repository stays private.
3. **Acceptance**: an owner makes the repository public.
4. **Camera-ready version**: complete the citation file (`CITATION.cff`) with the article as preferred citation, then tag the version (`v1.0.0`) and create a release. The archive integration (for instance Zenodo) then issues the DOI.
5. **Freeze**: set `lifecycle` to `archived`, then archive the repository (settings → Archive this repository).

Later corrections go into a new release, with its own DOI, after unarchiving. Thus, the cited version stays unchanged.
