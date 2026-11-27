"""Sources of board data, behind one small interface.

The HTTP layer depends on :class:`BoardProvider` only, so live GitHub data,
recorded sample data and caching compose freely.
"""

from __future__ import annotations

import json
import threading
import time
from collections.abc import Callable
from datetime import date
from pathlib import Path
from typing import Any, Protocol

from .config import Config
from .github import Transport, fetch_project
from .model import build_board


class BoardProvider(Protocol):
    def get(self, *, refresh: bool = False) -> dict[str, Any]: ...


class LiveProvider:
    """Reads the GitHub Project on every call."""

    def __init__(self, transport: Transport, config: Config) -> None:
        self._transport = transport
        self._config = config

    def get(self, *, refresh: bool = False) -> dict[str, Any]:
        config = self._config
        project = fetch_project(
            transport=self._transport,
            organization=config.organization,
            number=config.project_number,
            meeting_field=config.fields.meeting,
        )
        return build_board(project, config, date.today()).to_dict()


class SampleProvider:
    """Builds the board from recorded project data, for demonstrations and tests.

    The file has the shape returned by ``fetch_project`` plus a ``today`` member
    that pins the reference date, so the sample never goes stale.
    """

    def __init__(self, path: Path, config: Config) -> None:
        self._path = path
        self._config = config

    def get(self, *, refresh: bool = False) -> dict[str, Any]:
        recorded = json.loads(self._path.read_text(encoding="utf-8"))
        today = date.fromisoformat(recorded["today"])
        return build_board(recorded, self._config, today, demo=True).to_dict()


class CachedProvider:
    """Serves the last result for ``ttl`` seconds; thread-safe."""

    def __init__(
        self, inner: BoardProvider, ttl: float, clock: Callable[[], float] = time.monotonic
    ) -> None:
        self._inner = inner
        self._ttl = ttl
        self._clock = clock
        self._lock = threading.Lock()
        self._value: dict[str, Any] | None = None
        self._expires = 0.0

    def get(self, *, refresh: bool = False) -> dict[str, Any]:
        with self._lock:
            if refresh or self._value is None or self._clock() >= self._expires:
                self._value = self._inner.get(refresh=refresh)
                self._expires = self._clock() + self._ttl
            return self._value
