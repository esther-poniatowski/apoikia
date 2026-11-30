---
index: "[[docs/procedures/_index]]"
---

# Migrating a personal repository

The procedure transfers into the organization a repository that meets the membership criterion of the [taxonomy](../concepts/repository-taxonomy.md). Repositories used by other members migrate first, then those of published studies, then those of ongoing theses.

> [!NOTE] Fork before transfer
> A repository of an ongoing research project may first be forked into the organization, and transferred only when the project ends, by agreement between the lead of the team and its owner. The fork receives the planning entries of the project. However, it does not follow the original automatically, and is synchronized with **Sync fork**. Whether a transfer is accepted while the organization holds a fork of the repository is to verify at the first case.

## 1. Clean the repository (author)

- Scan the history for secrets (for instance with `gitleaks`), revoke any exposed credential, and purge it from the history.
- Remove large binaries from the history, and move the data to the storage of the organization.
- Choose the license.

## 2. Transfer

Repository settings → Transfer ownership, to the organization, under a name following the naming convention. The transfer keeps the history, the issues, the pull requests and the stars. In addition, GitHub redirects the former URLs and remotes.

## 3. Conform

- Set the custom properties and the topics.
- Grant access to the team of the project, through which the author receives Maintain or Admin.
- Add the missing mandatory files, either with `copier copy` over the existing tree, or by hand.
- Replace copied library code with dependencies on the shared libraries.
- Update the remotes of local clones: `git remote set-url origin <new-url>`.
- Never create a repository with the former name at the former location: it would break the redirection.

## 4. Freeze a published state

For a study already published: tag the cited state, create a release, archive it with a DOI if none exists, then archive the repository (see [Publishing a study](publish-a-study.md)).

Condition of completion: the repository passes the compliance check of the organization.
