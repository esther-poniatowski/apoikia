"""Command line: `apoikia validate | plan | apply SPEC`, and `apoikia meetings`.

Exit status: 0 when the organization matches the specification at the end of the command, 1 on
error, 2 when differences remain (found by `plan`, declined, or left by `apply` without
`--prune`), so that a scheduled job can detect drift.
"""

from __future__ import annotations

import argparse
import sys
from collections.abc import Callable, Sequence
from pathlib import Path

from apoikia import spec as specification
from apoikia.github import GhCli, GitHubApi, GitHubApiError
from apoikia.meetingboard import cli as meetings
from apoikia.plan import Plan, combine, execute
from apoikia.sections import SECTIONS

DRIFT = 2


def main(
    argv: Sequence[str] | None = None,
    api_factory: Callable[[], GitHubApi] = GhCli,
    confirm: Callable[[str], str] = input,
) -> int:
    arguments = _parser().parse_args(argv)
    if arguments.command == "meetings":
        return meetings.run(arguments)
    try:
        spec = specification.load(arguments.spec)
        if arguments.command == "validate":
            print(f"{arguments.spec} is valid.")
            return 0
        api = api_factory()
        plan = _plan(spec, api)
        print(plan.render())
        if arguments.command == "plan":
            return DRIFT if plan else 0
        return _apply(plan, spec, api, arguments, confirm)
    except (specification.SpecError, GitHubApiError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1


def _plan(spec: dict, api: GitHubApi) -> Plan:
    return combine([section.plan(spec, api) for section in SECTIONS])


def _apply(
    plan: Plan, spec: dict, api: GitHubApi, arguments: argparse.Namespace, confirm: Callable
) -> int:
    changes = plan.executable(arguments.prune)
    if not changes:
        return DRIFT if plan else 0
    question = f"Apply {len(changes)} change(s) to {spec['org_login']}? [y/N] "
    if not arguments.yes and confirm(question).strip().lower() not in {"y", "yes"}:
        print("Nothing applied.")
        return DRIFT
    print(f"Applied {execute(changes, api)} change(s).")
    remaining = _plan(spec, api)
    if remaining:
        print("Remaining differences:")
        print(remaining.render())
        return DRIFT
    return 0


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="apoikia", description="Administer a GitHub organization from its specification."
    )
    commands = parser.add_subparsers(dest="command", required=True)
    for name, help_text in (
        ("validate", "check the specification against the schema"),
        ("plan", "list the differences between the specification and the organization"),
        ("apply", "apply the differences after confirmation"),
    ):
        command = commands.add_parser(name, help=help_text)
        command.add_argument("spec", type=Path, help="path of spec.yml")
        if name == "apply":
            command.add_argument(
                "--prune", action="store_true", help="also remove what the specification omits"
            )
            command.add_argument("--yes", action="store_true", help="apply without confirmation")
    meetings.add_arguments(
        commands.add_parser("meetings", help="display the dashboard of the team meetings")
    )
    return parser
