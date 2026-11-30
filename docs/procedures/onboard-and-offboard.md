---
index: "[[docs/procedures/_index]]"
---

# Onboarding and offboarding

Arrivals and departures change memberships only, since access is never granted to an individual member (see [Access model](../concepts/access-model.md)).

## Onboarding

1. The member enables two-factor authentication on the account.
2. An owner adds the member to one population team, and to the teams of the projects concerned. For an intern or visitor, the end date is recorded.
3. The member reads the contribution guidelines of the `.github` repository.
4. The first repository of the member is generated from a template.

## Offboarding

One month before the departure:

1. The member transfers into the organization the repositories meeting the membership criterion (see [Migrating a personal repository](migrate-a-personal-repository.md)).
2. The `CODEOWNERS` files naming the member are updated, so that every library keeps two maintainers.
3. Access to secrets and self-hosted runners held personally is revoked.

At departure, the member moves to `alumni`, or becomes an outside collaborator on the repositories where the collaboration continues.
