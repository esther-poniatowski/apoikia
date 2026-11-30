---
index: "[[docs/procedures/_index]]"
---

# Adopting an organization

The procedure derives the instances of an organization from apoikia. The commands run in the conda environment `apoikia`, from a folder that holds the clones of the administration repositories of the organization, whereas the research repositories do not need a clone. The clones of the repositories `.github` and `.github-private` are named `github` and `github-private`, without the leading dot, so that they stay visible in a file browser:

```bash
gh repo clone <login>/.github github
gh repo clone <login>/.github-private github-private
```

## 1. Declare the organization specification

Create the private repository `.github-private` in the organization, and write its `admin/spec.yml` from [spec.example.yml](../../examples/spec.example.yml). Validate it against the schema:

```bash
check-jsonschema --schemafile <apoikia>/schemas/spec.schema.json github-private/admin/spec.yml
```

## 2. Render the `.github` repository

Render the template into the clone `github` (create the repository `.github` as a public repository if absent):

```bash
copier copy --data-file github-private/admin/spec.yml --data template=github gh:esther-poniatowski/apoikia github
```

An existing home page (`profile/README.md`) is kept. For any other file that already exists, Copier asks before overwriting it. Before rendering over existing contribution guidelines (`CONTRIBUTING.md`), move the decisions they state (data storage, maintainer, licenses, contact) into the corresponding keys of the specification (`spec.yml`). Each key left empty renders a TODO comment in place of its decision. Review the diff in the clone, then commit and push it.

## 3. Allow the reusable workflows

When the Actions policy of the organization restricts actions, add the pattern of apoikia to the allowed patterns (Organization settings → Actions → General). The pattern is declared in the key `actions.patterns_allowed` of the specification.

## 4. Apply the settings

Compare the organization with its specification, then apply the differences (see [apoikia command](../reference/apoikia-cli.md)):

```bash
apoikia plan github-private/admin/spec.yml
apoikia apply github-private/admin/spec.yml
```

The command applies `settings` and `teams`. However, the command does not apply the other sections (`actions`, `labels`) yet (see [TODO](../../TODO.md)). Until then, apply them by hand from the specification.

## 5. Render the planning repository

The meetings, the project tracking and the discussions of the team are set up by [Setting up the planning of a team](set-up-the-planning.md), which renders the template `team-workspace` into a private repository of the organization.

## Updating an organization

After a change in apoikia, merge it into the rendered copy from the clone `github`:

```bash
copier update --data-file ../github-private/admin/spec.yml
```
