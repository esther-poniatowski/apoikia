import shutil
from pathlib import Path

import pytest

from apoikia.cli import DRIFT, main
from fake_github import FakeOrganization

EXAMPLE = Path(__file__).parents[1] / "examples" / "spec.example.yml"


def spec_file(tmp_path: Path, text: str) -> Path:
    path = tmp_path / "spec.yml"
    path.write_text(text)
    return path


MINIMAL = """
org_login: lab
org_name: Lab
settings:
  members_can_create_public_repositories: false
teams:
  - name: staff
    privacy: closed
    maintainers: [ada]
"""


def test_example_specification_is_valid(tmp_path):
    copy = tmp_path / "spec.yml"
    shutil.copy(EXAMPLE, copy)
    assert main(["validate", str(copy)]) == 0


def test_invalid_specification_is_rejected(tmp_path, capsys):
    path = spec_file(tmp_path, "org_login: lab\norg_name: Lab\nsettings: {color: blue}\n")
    assert main(["validate", str(path)]) == 1
    assert "does not match the schema" in capsys.readouterr().err


def test_login_declared_twice_in_a_team_is_rejected(tmp_path, capsys):
    path = spec_file(
        tmp_path,
        "org_login: lab\norg_name: Lab\nsettings: {}\n"
        "teams: [{name: staff, members: [ada], maintainers: [Ada]}]\n",
    )
    assert main(["validate", str(path)]) == 1
    assert "both maintainers and members" in capsys.readouterr().err


def test_plan_reports_drift_without_writing(tmp_path, capsys):
    org = FakeOrganization("lab", {"members_can_create_public_repositories": True})
    assert main(["plan", str(spec_file(tmp_path, MINIMAL))], api_factory=lambda: org) == DRIFT
    assert org.sent == []
    assert "members_can_create_public_repositories: true -> false" in capsys.readouterr().out


def test_apply_requires_confirmation(tmp_path):
    org = FakeOrganization("lab", {"members_can_create_public_repositories": True})
    path = str(spec_file(tmp_path, MINIMAL))
    assert main(["apply", path], api_factory=lambda: org, confirm=lambda _: "n") == DRIFT
    assert org.sent == []


@pytest.mark.parametrize("prune, expected", [(False, DRIFT), (True, 0)])
def test_apply_then_verify(tmp_path, prune, expected):
    org = FakeOrganization("lab", {"members_can_create_public_repositories": True}, creator="eve")
    path = str(spec_file(tmp_path, MINIMAL))
    arguments = ["apply", path, "--yes"]
    assert main(arguments, api_factory=lambda: org) == DRIFT  # GitHub adds the creator to the team
    if prune:
        arguments.append("--prune")
    assert main(arguments, api_factory=lambda: org) == expected
