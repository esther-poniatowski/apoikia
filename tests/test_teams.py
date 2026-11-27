from apoikia.plan import Action, Plan, execute
from apoikia.sections.teams import TeamsSection
from fake_github import FakeOrganization


def plan(spec, org):
    return Plan(tuple(TeamsSection().plan(spec, org)))


def test_creates_missing_team_with_its_members():
    org = FakeOrganization("lab", {})
    spec = {"org_login": "lab", "teams": [{"name": "phd", "privacy": "closed", "members": ["Ada"]}]}
    changes = plan(spec, org).changes
    assert [(c.action, c.detail) for c in changes] == [
        (Action.CREATE, "team (closed)"),
        (Action.CREATE, "ada as member"),
    ]


def test_creator_added_by_github_is_pruned_on_the_next_plan():
    org = FakeOrganization("lab", {}, creator="admin")
    spec = {"org_login": "lab", "teams": [{"name": "phd", "members": ["ada"]}]}
    execute(plan(spec, org).changes, org)
    remaining = plan(spec, org)
    assert [(c.detail, c.destructive) for c in remaining.changes] == [
        ("admin (maintainer) not declared", True)
    ]
    assert remaining.executable(prune=False) == ()
    execute(remaining.executable(prune=True), org)
    assert not plan(spec, org)


def test_role_change_and_attribute_update():
    org = FakeOrganization("lab", {})
    org.add_team("staff", {"ada": "member"}, privacy="secret", description="old")
    spec = {
        "org_login": "lab",
        "teams": [
            {"name": "staff", "privacy": "closed", "description": "new", "maintainers": ["ada"]}
        ],
    }
    details = [c.detail for c in plan(spec, org).changes]
    assert details == [
        "description: 'old' -> 'new'",
        "privacy: 'secret' -> 'closed'",
        "ada as maintainer",
    ]


def test_memberships_unmanaged_without_member_keys():
    org = FakeOrganization("lab", {})
    org.add_team("staff", {"ada": "member"}, privacy="closed")
    spec = {"org_login": "lab", "teams": [{"name": "staff", "privacy": "closed"}]}
    assert not plan(spec, org)


def test_undeclared_team_is_destructive():
    org = FakeOrganization("lab", {})
    org.add_team("legacy")
    changes = plan({"org_login": "lab", "teams": []}, org).changes
    assert [(c.action, c.target, c.destructive) for c in changes] == [
        (Action.DELETE, "legacy", True)
    ]


def test_absent_section_is_unmanaged():
    org = FakeOrganization("lab", {})
    org.add_team("legacy")
    assert not plan({"org_login": "lab"}, org)
