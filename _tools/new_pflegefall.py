#!/usr/bin/env python3
"""Legt einen neuen Pflegefall aus der Vorlage an. Nur Standardbibliothek."""

from __future__ import annotations

import json
import re
import sys
import unicodedata
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent


def slugify(text: str) -> str:
    text = (
        text.replace("ä", "ae").replace("ö", "oe").replace("ü", "ue")
        .replace("Ä", "Ae").replace("Ö", "Oe").replace("Ü", "Ue")
        .replace("ß", "ss")
    )
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    text = re.sub(r"[^a-zA-Z0-9]+", "-", text.lower()).strip("-")
    return text[:48].strip("-") or "pflegefall"


def main(argv: list[str]) -> int:
    if not argv:
        print('Aufruf: python -I _tools/new_pflegefall.py "Kurzer Titel"')
        return 2
    title = " ".join(argv).strip()
    if not title:
        print('Der Titel darf nicht leer sein.')
        return 2
    template = ROOT / "_templates" / "pflege-auftrag.md"
    if not template.is_file():
        print(f"Vorlage fehlt: {template}")
        return 1
    folder = ROOT / "pflege" / "anfragen"
    folder.mkdir(parents=True, exist_ok=True)
    today = date.today().isoformat()
    base = f"{today}-{slugify(title)}"
    run_id, suffix = base, 2
    while (folder / f"{run_id}.md").exists():
        run_id = f"{base}-{suffix}"
        suffix += 1
    for stage in ("01_analyse", "02_anwenden"):
        (ROOT / "pflege" / stage / "output").mkdir(parents=True, exist_ok=True)
    (ROOT / "pflege" / "entscheidungen").mkdir(parents=True, exist_ok=True)
    text = template.read_text(encoding="utf-8")
    text = (
        text.replace("__ID__", run_id)
        .replace("__TITEL_JSON__", json.dumps(title, ensure_ascii=False))
        .replace("__TITEL__", title)
        .replace("__DATUM__", today)
    )
    target = folder / f"{run_id}.md"
    with target.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(f"Pflegefall angelegt: pflege/anfragen/{run_id}.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
