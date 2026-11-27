from apoikia.plan import Action
from apoikia.sections.settings import SettingsSection
from fake_github import FakeOrganization

SPEC = {
    "org_login": "lab",
    "settings": {
        "default_repository_permission": "read",
        "members_can_create_public_repositories": False,
    },
}


def test_reports_only_declared_keys_that_differ():
    org = FakeOrganization(
        "lab",
        {
            "default_repository_permission": "read",
            "members_can_create_public_repositories": True,
            "members_can_fork_private_repositories": True,
        },
    )
    changes = SettingsSection().plan(SPEC, org)
    assert [(c.action, c.target, c.detail) for c in changes] == [
        (Action.UPDATE, "members_can_create_public_repositories", "true -> false")
    ]
    assert changes[0].requests[0].body == {"members_can_create_public_repositories": False}


def test_absent_section_is_unmanaged():
    org = FakeOrganization("lab", {"default_repository_permission": "admin"})
    assert SettingsSection().plan({"org_login": "lab"}, org) == []
