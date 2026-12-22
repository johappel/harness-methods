#!/usr/bin/env python3
"""Erzeugt _pilot/UEBERSICHT.md aus den Dateien. Nur Standardbibliothek."""

from __future__ import annotations

from datetime import datetime
from pathlib import Path
from urllib.parse import quote


ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "UEBERSICHT.md"


def frontmatter(path: Path) -> dict[str, str]:
    """Liest einfache Frontmatter-Felder (key: value) aus einer Datei."""
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError:
        return {}
    if not lines or lines[0].strip() != "---":
        return {}
    data: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if not line.strip() or line.lstrip().startswith("#") or ":" not in line:
            continue
        key, raw = line.split(":", 1)
        value = raw.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        data[key.strip()] = value
    return data


def adoption_status(proposal: str) -> str:
    """Status des Pflegefalls, dessen Analyse im Feld uebernahme steht."""
    sheet = ROOT.parent / "pflege" / "entscheidungen" / Path(proposal).name
    return frontmatter(sheet).get("status") or "Status unbekannt"


def visible(folder: Path) -> list[Path]:
    if not folder.is_dir():
        return []
    return sorted(p for p in folder.glob("*.md") if not p.name.startswith("_"))


def link(path: Path, label: str | None = None) -> str:
    relative = path.relative_to(ROOT).as_posix()
    return f"[{label or path.stem}](<{quote(relative)}>)"


def title(path: Path, data: dict[str, str]) -> str:
    return data.get("titel") or path.stem


def add_files(lines: list[str], folder: Path, empty: str) -> None:
    files = visible(folder)
    if not files:
        lines.append(empty)
        return
    for path in files:
        data = frontmatter(path)
        label = title(path, data)
        extra = []
        if data.get("frist"):
            extra.append(f"Frist {data['frist']}")
        if data.get("status"):
            extra.append(f"Status {data['status']}")
        if data.get("auftrag"):
            extra.append(f"Auftrag {data['auftrag']}")
        suffix = " · " + " · ".join(extra) if extra else ""
        lines.append(f"- {link(path, label)}{suffix}")


def main() -> int:
    now = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M %Z")
    lines: list[str] = [
        "# Pilot – Übersicht",
        "",
        f"Erzeugt am {now} durch `python -I _pilot/_tools/uebersicht.py`. "
        "Nicht von Hand bearbeiten.",
        "",
        "Leitfaden: [Pilot-Landkarte](CONTEXT.md)",
        "",
        "Offene Pflegefreigaben außerhalb des Piloten: "
        "[globale Entscheidungsübersicht](../_meta/entscheidungen.md)",
        "",
        "## Eingang",
    ]

    incoming = visible(ROOT / "Eingang" / "neu")
    if incoming:
        for path in incoming:
            lines.append(f"- neu: {link(path, title(path, frontmatter(path)))}")
    else:
        lines.append("- neu: keine")
    unclear = visible(ROOT / "Eingang" / "unklar")
    if unclear:
        for path in unclear:
            lines.append(f"- unklar: {link(path, title(path, frontmatter(path)))}")
    else:
        lines.append("- unklar: keine")
    lines.append(f"- verarbeitet: {len(visible(ROOT / 'Eingang' / 'verarbeitet'))}")

    lines.extend(["", "## Aufträge"])
    tasks = sorted(
        path
        for path in (ROOT / "Auftraege").iterdir()
        if path.is_dir() and not path.name.startswith("_") and (path / "auftrag.md").is_file()
    )
    if tasks:
        for task in tasks:
            data = frontmatter(task / "auftrag.md")
            parts = [f"Status {data.get('status', '?')}"]
            if data.get("frist"):
                parts.append(f"Frist {data['frist']}")
            if data.get("uebernahme"):
                parts.append(f"Übernahmevorschlag: {adoption_status(data['uebernahme'])}")
            label = f"{task.name} – {data.get('titel', 'ohne Titel')}"
            lines.append(f"- {link(task / 'auftrag.md', label)} · " + " · ".join(parts))
    else:
        lines.append("- keine Aufträge")

    lines.extend(["", "## Offene Pilotentscheidungen"])
    decisions = visible(ROOT / "Entscheidungen" / "offen")
    pending = [p for p in decisions if frontmatter(p).get("status") != "entschieden"]
    answered = [p for p in decisions if frontmatter(p).get("status") == "entschieden"]
    if pending:
        for path in pending:
            data = frontmatter(path)
            suffix = f" · Auftrag {data['auftrag']}" if data.get("auftrag") else ""
            if data.get("frist"):
                suffix += f" · Frist {data['frist']}"
            lines.append(f"- {link(path, title(path, data))}{suffix}")
    else:
        lines.append("- keine")
    if answered:
        lines.append("- bereits beantwortet, wird beim nächsten Lauf übernommen:")
        for path in answered:
            lines.append(f"  - {link(path, title(path, frontmatter(path)))}")

    lines.extend(["", "## Prüfhinweise"])
    hints = visible(ROOT / "Pruefhinweise" / "offen")
    open_hints = [p for p in hints if frontmatter(p).get("status") != "erledigt"]
    done_hints = [p for p in hints if frontmatter(p).get("status") == "erledigt"]
    if open_hints:
        for path in open_hints:
            data = frontmatter(path)
            suffix = f" · Schwere {data.get('schwere', '?')}"
            if data.get("ort"):
                suffix += f" · Ort {data['ort']}"
            lines.append(f"- {link(path, title(path, data))}{suffix}")
    else:
        lines.append("- keine")
    if done_hints:
        lines.append("- bereits erledigt, werden beim nächsten Lauf übernommen:")
        for path in done_hints:
            lines.append(f"  - {link(path, title(path, frontmatter(path)))}")

    lines.extend(["", "## Abschlussberichte"])
    reports = visible(ROOT / "Abschluesse")
    if reports:
        for path in reports:
            data = frontmatter(path)
            lines.append(f"- {link(path, title(path, data))}")
    else:
        lines.append("- keine")

    lines.extend(["", "## Letzte Läufe"])
    runs = visible(ROOT / "Laeufe")
    if runs:
        for path in runs[-5:]:
            lines.append(f"- {link(path)}")
    else:
        lines.append("- keine")
    lines.append("")

    OUT.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"UEBERSICHT.md geschrieben: {len(pending)} offen, "
          f"{len(open_hints)} Prüfhinweise, {len(tasks)} Aufträge.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
