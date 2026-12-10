"""v1: provisional line from the research session.

Angle: irreversibility. The field clusters on read-twice, ask-what-done-
looks-like, and leave-a-note-for-tomorrow-you; no scanned title used
blast radius. Three concrete irreversible verbs (send, delete, payment)
give the new agent something to do, and the doors metaphor is the
repeatable handle.
"""

import os
from pathlib import Path

LINE = (
    "On day one, learn which doors lock behind you: before any send, "
    "delete, or payment, name who it touches and how you'd undo it."
)


def resolve_output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def emit(line: str, directory: Path) -> None:
    try:
        directory.mkdir(parents=True, exist_ok=True)
        entry = directory / "entry.txt"
        entry.write_text(line, encoding="utf-8")
        entry.chmod(0o644)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    emit(LINE, resolve_output_dir())
