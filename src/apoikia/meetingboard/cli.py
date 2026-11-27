"""Command `apoikia meetings`, also run as `python -m apoikia.meetingboard`."""

from __future__ import annotations

import argparse
import sys
import webbrowser
from pathlib import Path

from . import config as configuration
from .github import GitHubError, HttpTransport, token_from_environment_or_cli
from .providers import BoardProvider, CachedProvider, LiveProvider, SampleProvider
from .web import export_page, serve

SAMPLE = Path(__file__).with_name("sample_project.json")


def add_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--config",
        type=Path,
        default=Path("config.toml"),
        help="configuration of the dashboard (default: config.toml in the current folder)",
    )
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--demo", action="store_true", help="use the bundled sample data")
    parser.add_argument("--no-open", action="store_true", help="do not open the browser")
    parser.add_argument(
        "--export",
        type=Path,
        metavar="FILE",
        help="write a self-contained HTML snapshot to FILE and exit",
    )


def _provider(args: argparse.Namespace) -> BoardProvider:
    if args.demo:
        # Sample data never needs the organization settings, so defaults suffice.
        settings = configuration.parse({"organization": "sample", "project_number": 1})
        return SampleProvider(SAMPLE, settings)
    settings = configuration.load(args.config)
    live = LiveProvider(HttpTransport(token_from_environment_or_cli), settings)
    return CachedProvider(live, ttl=settings.cache_seconds)


def run(args: argparse.Namespace) -> int:
    try:
        provider = _provider(args)
        if args.export:
            args.export.write_text(export_page(provider.get()), encoding="utf-8")
            print(
                f"Snapshot written to {args.export}. It contains the board data: keep it private."
            )
            return 0
        server = serve(provider, args.port)
    except (configuration.ConfigError, GitHubError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    url = f"http://127.0.0.1:{args.port}/"
    print(f"Meeting dashboard running at {url} (this machine only). Press Ctrl+C to stop.")
    if not args.no_open:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print()
    finally:
        server.server_close()
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="apoikia meetings",
        description="Private meeting dashboard for a GitHub Project, served on this machine only.",
    )
    add_arguments(parser)
    return run(parser.parse_args(argv))
