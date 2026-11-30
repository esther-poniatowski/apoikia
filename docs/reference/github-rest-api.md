---
index: "[[docs/reference/_index]]"
---

# GitHub REST API

The organization specification is applied through the GitHub REST API. The API is versioned by date, through the header `X-GitHub-Api-Version`. The command `gh api` sends a supported version by default. The entries below were verified on 2026-11-14 against the documentation pages linked in each section.

## Custom properties

Source: [REST API endpoints for custom properties](https://docs.github.com/en/rest/orgs/custom-properties). Interface: [Managing custom properties for repositories in your organization](https://docs.github.com/en/organizations/managing-organization-settings/managing-custom-properties-for-repositories-in-your-organization).

| Operation | Endpoint |
|---|---|
| List the definitions | `GET /orgs/{org}/properties/schema` |
| Create or replace several definitions | `PATCH /orgs/{org}/properties/schema` (body: `properties`, an array of definitions) |
| Read one definition | `GET /orgs/{org}/properties/schema/{custom_property_name}` |
| Create or replace one definition | `PUT /orgs/{org}/properties/schema/{custom_property_name}` |
| Remove one definition | `DELETE /orgs/{org}/properties/schema/{custom_property_name}` |
| List the values of the repositories | `GET /orgs/{org}/properties/values` |
| Set values on repositories | `PATCH /orgs/{org}/properties/values` (body: `repository_names`, at most 30, and `properties`) |
| Read or set the values of one repository | `GET` or `PATCH /repos/{owner}/{repo}/properties/values` |

Fields of a definition:

| Field | Type | Values |
|---|---|---|
| `property_name` | string | Required in the batch body, but taken from the path in `PUT` |
| `value_type` | string, required | `string`, `single_select`, `multi_select`, `true_false`, `url` |
| `required` | boolean | |
| `default_value` | string, array or null | |
| `description` | string or null | |
| `allowed_values` | array of strings or null | Ordered, with at most 200 values |
| `values_editable_by` | string or null | `org_actors`, `org_and_repo_actors` |
| `require_explicit_values` | boolean | Whether a value must be set explicitly |

The batch endpoint replaces each definition entirely: an omitted optional field returns to its default. Defining properties requires an organization owner, or the fine-grained permission `custom_properties_org_definitions_manager`. In addition, a fine-grained token needs the organization permission "Custom properties" (admin).

## Teams

Sources: [REST API endpoints for teams](https://docs.github.com/en/rest/teams/teams), [REST API endpoints for team members](https://docs.github.com/en/rest/teams/members).

| Operation | Endpoint | Main fields |
|---|---|---|
| Create a team | `POST /orgs/{org}/teams` | `name`, `description`, `privacy` (`closed` visible, `secret`), `parent_team_id` |
| Grant access to a repository | `PUT /orgs/{org}/teams/{team_slug}/repos/{owner}/{repo}` | `permission`: `pull`, `triage`, `push`, `maintain`, `admin` |
| Add or update a member | `PUT /orgs/{org}/teams/{team_slug}/memberships/{username}` | `role`: `member`, `maintainer` |

## Other endpoints applied by the specification

| Concern | Source |
|---|---|
| Organization settings (base permission, member privileges) | [Organizations](https://docs.github.com/en/rest/orgs/orgs) |
| Actions policy | [Actions permissions](https://docs.github.com/en/rest/actions/permissions) |
| Rulesets | [Organization rules](https://docs.github.com/en/rest/orgs/rules) |
| Labels | [Labels](https://docs.github.com/en/rest/issues/labels) |
| Outside collaborators | [Outside collaborators](https://docs.github.com/en/rest/orgs/outside-collaborators) |
| Security settings | [Code security configurations](https://docs.github.com/en/rest/code-security/configurations) |

The fields of these endpoints are verified when the script applying them is written.
