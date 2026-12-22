#!/usr/bin/env python3
"""Baut die öffentliche Beziehungsseite für GitHub Pages. Nur Standardbibliothek.

Aufruf: python -I _tools/pages.py <Zielordner> [URL des Repos inkl. Branch]
Links auf Markdown-Notizen zeigen auf GitHub, weil Pages nur die Grafik ausliefert.
"""

from __future__ import annotations

import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
DEFAULT_BLOB = "https://github.com/johappel/harness-methods/blob/main"


def build(target: Path, blob: str = DEFAULT_BLOB) -> None:
    page = (ROOT / "_meta" / "beziehungen.html").read_text(encoding="utf-8")
    for old, new in (
        ("'beziehungen.md'", f"'{blob}/_meta/beziehungen.md'"),
        ("'../concepts/'", f"'{blob}/concepts/'"),
    ):
        if old not in page:
            raise SystemExit(f"Link {old} nicht gefunden – pages.py an index.py anpassen.")
        page = page.replace(old, new)
    target.mkdir(parents=True, exist_ok=True)
    (target / "index.html").write_text(page, encoding="utf-8", newline="\n")
    svg = (ROOT / "_meta" / "beziehungen.svg").read_text(encoding="utf-8")
    (target / "beziehungen.svg").write_text(svg, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    build(Path(sys.argv[1]), *sys.argv[2:3])
