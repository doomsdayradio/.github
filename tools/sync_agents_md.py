#!/usr/bin/env python3
"""Fügt den Doomsday-Standardblock in eine AGENTS.md ein oder aktualisiert ihn.

Der Block steht zwischen Markern am Dateianfang. Alles außerhalb bleibt
unverändert. Aufruf: sync_agents_md.py <AGENTS.md> <block.md>
Exit-Code 0 immer; Ausgabe "changed" oder "unchanged".
"""
from __future__ import annotations

import sys
from pathlib import Path

START = "<!-- doomsday-standard:start -->"
END = "<!-- doomsday-standard:end -->"
HEADING = "# Doomsday Radio – Standard"
DEFAULT_TITLE = "# Agentenregeln"


def render_block(block: str) -> str:
    return f"{START}\n{HEADING}\n\n{block.strip()}\n{END}\n"


def apply_block(text: str, block: str) -> str:
    rendered = render_block(block)
    if START in text and END in text:
        head, rest = text.split(START, 1)
        _, tail = rest.split(END, 1)
        return head + rendered.rstrip("\n") + tail
    if not text.strip():
        return f"{rendered}\n{DEFAULT_TITLE}\n"
    return f"{rendered}\n{text.lstrip(chr(10))}"


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print("Aufruf: sync_agents_md.py <AGENTS.md> <block.md>", file=sys.stderr)
        return 2
    target, block_file = Path(argv[1]), Path(argv[2])
    old = target.read_text(encoding="utf-8") if target.exists() else ""
    new = apply_block(old, block_file.read_text(encoding="utf-8"))
    if new == old:
        print("unchanged")
        return 0
    target.write_text(new, encoding="utf-8")
    print("changed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
