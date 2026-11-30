---
index: "[[docs/procedures/_index]]"
---

# Defining the classification

The procedure produces the custom properties and the topic vocabulary of an organization, following the principles of [Classification](../concepts/classification.md). Decisions come first, configuration second: no property is created before its values are defined and approved.

## 1. List the consumers

For each candidate property, name the ruleset, report or automation that reads it. A candidate without consumer is dropped.

## 2. Define the allowed values

For each single-select property:

1. Enumerate the values from the repositories that exist and those expected.
2. Check that the values are mutually exclusive and collectively exhaustive. Then add the sentinel `unclassified` as default, and a residual value where needed.
3. Merge two values when no rule or report treats them differently.
4. Write a one-line definition for each value, and the rule that resolves overlaps.
5. Align the values of `type` with the prefixes of repository names.

## 3. Define the topic vocabulary

1. Collect the keywords of the recent publications of the team.
2. Cluster them, and keep one canonical term per cluster, spelled as GitHub spells it when the topic already exists.
3. Separate domains from methods and applications.
4. Record the rejected aliases next to each canonical term.
5. Declare the vocabulary in the key `topics` of the specification (`spec.yml`).

## 4. Record and approve

The definitions are recorded in the administration repository of the organization and approved by the PI (gate G0 of the [setup](set-up-an-organization.md)).

## 5. Create the properties

In the interface: Organization settings → Repository → Custom properties → New property.

Through the API, one call per property. Since the definition contains arrays, it is sent as JSON:

```bash
gh api --method PUT /orgs/<org>/properties/schema/type --input - <<'JSON'
{
  "value_type": "single_select",
  "required": true,
  "default_value": "unclassified",
  "require_explicit_values": true,
  "description": "Kind of repository; drives the rulesets",
  "allowed_values": ["unclassified", "tool", "study", "experiment", "dataset", "manuscript", "website", "sandbox", "meta"],
  "values_editable_by": "org_actors"
}
JSON
```

The batch endpoint (`PATCH /orgs/<org>/properties/schema`) replaces each definition it receives entirely: an omitted optional field returns to its default (for instance `values_editable_by` returns to `org_actors`). Therefore, each call sends complete definitions. Field names and endpoints are listed in [GitHub REST API](../reference/github-rest-api.md).

## 6. Set the values

Values are set per repository (repository settings → Custom properties), or in batches of at most 30 repositories:

```bash
gh api --method PATCH /orgs/<org>/properties/values --input - <<'JSON'
{
  "repository_names": [".github", ".github-private"],
  "properties": [{"property_name": "type", "value": "meta"}]
}
JSON
```

Condition of completion: `gh api /orgs/<org>/properties/values` lists no repository whose `type` is `unclassified`.
