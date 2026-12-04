---
index: "[[docs/concepts/_index]]"
---

# Classification

Two mechanisms describe repositories, with distinct functions: **custom properties** encode administrative facts that drive policy; **topics** encode scientific content for discovery. An administrative fact never goes into a topic, and a scientific theme never goes into a property.

| | Custom properties | Topics |
|---|---|---|
| Schema | Typed, controlled vocabulary | Free-form labels |
| Defined by | Owners, at the level of the organization | Repository admins, per repository |
| Purpose | Targeting of rulesets, audit, reports | Public discovery, search |
| Example | `type = tool` | `eeg`, `bayesian-inference` |

## Custom properties

A schema is the list of property definitions applied to every repository of the organization. Each definition carries the following attributes (field names of the REST API in parentheses):

| Attribute | Meaning | Rule |
|---|---|---|
| Name (`property_name`) | Identifier | Short, lowercase |
| Type (`value_type`) | `string`, `single_select`, `multi_select`, `true_false`, `url` | Single select whenever the values can be enumerated |
| Allowed values (`allowed_values`) | Enumerated domain, at most 200 values | See the criteria below |
| Required (`required`) | Every repository holds a value | Yes for every property that drives a ruleset |
| Default (`default_value`) | Value of the repositories that set none | A sentinel value, never a real category |
| Explicit values (`require_explicit_values`) | A value must be set explicitly, rather than inherited from the default | Yes for policy-driving properties |
| Editable by (`values_editable_by`) | `org_actors` (owners) or `org_and_repo_actors` (also repository admins) | `org_actors` for policy-driving properties |

### Justification of a property

A property is created only if a ruleset, a report or an automation consumes it. Metadata that is not read decays.

### Who edits the values

When repository admins can edit `type`, a member holding Admin on a repository can reclassify a tool as `sandbox` and escape its ruleset. Therefore, policy-driving properties (`type`, `lifecycle`) are editable by owners only, whereas descriptive properties (`funding`) can be delegated.

### Default value

A default that names a real category grants that category silently to every unclassified repository. When the default is the most permissive category (`sandbox`), forgetting to classify a repository grants the most lenient treatment: the wrong failure mode. Two mechanisms prevent it:

- `require_explicit_values: true` forces an explicit value, so that no repository inherits the default;
- a sentinel value `unclassified`, used as default, marks the repositories that predate the schema, so that the compliance check reports them until an owner classifies them.

### Criteria for the allowed values

The values of a single-select property form a partition of the repositories:

1. **Mutually exclusive**: each repository fits exactly one value. Overlaps are resolved by a rule stated in the definition, for instance "`tool` when another repository depends on it, otherwise `study`".
2. **Collectively exhaustive**: every repository fits some value, hence the sentinel `unclassified` and a residual value such as `other`.
3. **Policy-relevant**: two values are distinct only if some rule or report treats them differently. Indeed, a distinction can be added later, whereas removing one forces a reclassification.
4. **Stable**: values describe what a repository is (`type`) or its stage (`lifecycle`), never transient facts such as the person currently working on it.

Each value receives a one-line definition, since an undefined category is applied inconsistently. The kind of a repository is carried by `type`, not by its name: a naming pattern can be recommended but not imposed, since repositories brought into an organization as forks keep the name of their source.

### Proposed schema

| Property | Type | Allowed values | Default | Editable by |
|---|---|---|---|---|
| `type` | single select | `unclassified`, `tool`, `study`, `experiment`, `dataset`, `manuscript`, `website`, `sandbox`, `meta` | `unclassified` | Owners |
| `language` | single select | `python`, `matlab`, `mixed`, `other` | `other` | Owners and repository admins |
| `lifecycle` | single select | `active`, `frozen`, `archived` | `active` | Owners |
| `funding` | string | Grant identifier | Empty | Owners and repository admins |

Property values are public on public repositories: no confidential information (such as the terms of a grant) is stored in them.

## Topics

Topics are public labels: lowercase, hyphen-separated, at most 50 characters, at most 20 per repository. Since GitHub does not enforce a vocabulary, the organization specification declares one in its key `topics`.

Construction of the vocabulary:

1. **Two levels**: domains (3 to 6 terms, e.g. `neuroscience`, `signal-processing`) and methods or applications (10 to 25 terms, e.g. `optimal-transport`, `bayesian-inference`, `eeg`).
2. **Existing names**: where GitHub already lists a topic (`https://github.com/topics/<name>`), its spelling is adopted, so that repositories appear on its page.
3. **Normalization**: full words rather than abbreviations (`reinforcement-learning`, not `rl`), singular forms, and one canonical term per concept, the synonyms being recorded as rejected aliases.
4. **Exclusion of administrative facts**: `study`, `python` or `active` belong to custom properties.
5. **Evolution**: a term is added by pull request on the organization specification. In turn, the compliance check verifies that every topic of a repository belongs to the vocabulary.

A practical starting point: collect the keywords of the last twenty publications of the team, cluster them, and keep one canonical term per cluster.
