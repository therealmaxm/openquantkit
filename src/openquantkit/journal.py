"""Trade journaling (v0.1 foundation).

A minimal, file-backed journal so traders can attach notes/tags to trades. This
is intentionally small in v0.1; richer journaling (setups, screenshots, review
workflow) is planned for v0.2 — see ROADMAP.
"""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from datetime import date
from pathlib import Path


@dataclass
class JournalEntry:
    """A single journal note about a trade or trading session."""

    note: str
    symbol: str | None = None
    tags: list[str] = field(default_factory=list)
    created: str = field(default_factory=lambda: date.today().isoformat())


class Journal:
    """A simple JSON-file-backed collection of journal entries."""

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)
        self.entries: list[JournalEntry] = []
        if self.path.exists():
            self.load()

    def add(
        self, note: str, symbol: str | None = None, tags: list[str] | None = None
    ) -> JournalEntry:
        """Add an entry and persist the journal to disk."""
        entry = JournalEntry(note=note, symbol=symbol, tags=tags or [])
        self.entries.append(entry)
        self.save()
        return entry

    def load(self) -> None:
        """Load entries from the backing JSON file."""
        data = json.loads(self.path.read_text())
        self.entries = [JournalEntry(**item) for item in data]

    def save(self) -> None:
        """Persist all entries to the backing JSON file."""
        self.path.write_text(json.dumps([asdict(e) for e in self.entries], indent=2))
