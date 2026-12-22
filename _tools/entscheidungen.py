#!/usr/bin/env python3
"""Pflege-Entscheidungen: Zustandsblatt, Prüfung und erzeugte Übersicht.

Nur Standardbibliothek. Die HTML-/Chat-Darstellung ist eine Sicht auf diese
Dateien; der Zustand selbst lebt im Entscheidungsblatt.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import date
from pathlib import Path
from typing import Optional


ROOT = Path(__file__).resolve().parent.parent
RECORD_DIR = ROOT / "pflege" / "entscheidungen"
OVERVIEW = ROOT / "_meta" / "entscheidungen.md"

FIELD_ORDER = [
    "typ",
    "id",
    "status",
    "revision",
    "vorschlag",
    "vorschlag_sha256",
    "aktualisiert",
    "entschieden_von",
    "entschieden_am",
    "freigegeben_fuer_revision",
]
WAITING = "wartet_auf_freigabe"
QUESTION_OPEN = "rueckfrage_offen"
APPROVED = {"freigegeben", "in_anwendung", "umgesetzt", "blockiert"}
DECIDED = APPROVED | {"abgelehnt"}
VALID_STATUS = {WAITING, QUESTION_OPEN} | DECIDED
MANIFEST_DIR = ROOT / "pflege" / "02_anwenden" / "output"
# Erzeugte Dateien, die die Umsetzung zwangsläufig ändert (siehe Nachkontrolle).
GENERATED = {
    "_meta/check.md",
    "_meta/entscheidungen.md",
    "_meta/graph.jsonl",
    "_meta/viz.html",
    "_meta/beziehungen.html",
    "_meta/beziehungen.svg",
    "log.md",
}


class FlowError(ValueError):
    """Ein Zustandswechsel ist nach dem Vertrag nicht erlaubt."""


def _norm_newlines(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def sha256_file(path: Path) -> str:
    text = _norm_newlines(path.read_text(encoding="utf-8"))
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _read_document(path: Path) -> tuple[dict[str, str], str]:
    text = _norm_newlines(path.read_text(encoding="utf-8"))
    if not text.startswith("---\n"):
        raise FlowError(f"{path}: kein YAML-Frontmatter.")
    end = text.find("\n---\n", 4)
    if end < 0:
        raise FlowError(f"{path}: Frontmatter nicht geschlossen.")
    header = text[4:end]
    body = text[end + 5:]
    fields: dict[str, str] = {}
    for line in header.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            raise FlowError(f"{path}: unlesbare Frontmatter-Zeile: {line!r}")
        key, raw = line.split(":", 1)
        key, raw = key.strip(), raw.strip()
        if raw.startswith('"'):
            try:
                value = json.loads(raw)
            except json.JSONDecodeError as exc:
                raise FlowError(f"{path}: ungültiger String bei {key}: {exc}") from exc
        elif raw.startswith("'") and raw.endswith("'") and len(raw) >= 2:
            value = raw[1:-1].replace("''", "'")
        else:
            value = raw
        fields[key] = str(value)
    return fields, body


def _scalar(value: object) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int):
        return str(value)
    return json.dumps(str(value), ensure_ascii=False)


def _render_document(fields: dict[str, object], body: str) -> str:
    keys = FIELD_ORDER + [key for key in fields if key not in FIELD_ORDER]
    lines = ["---"]
    for key in keys:
        if key in fields:
            lines.append(f"{key}: {_scalar(fields[key])}")
    lines.append("---")
    return "\n".join(lines) + "\n" + body.rstrip("\n") + "\n"


def _record_path(record_id: str) -> Path:
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]+", record_id):
        raise FlowError(f"Ungültige Pflege-ID: {record_id!r}")
    return RECORD_DIR / f"{record_id}.md"


def _write_record(path: Path, fields: dict[str, object], body: str) -> None:
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(_render_document(fields, body))


def _proposal_path(path: Path, fields: dict[str, str]) -> Path:
    raw = fields.get("vorschlag", "").strip()
    if not raw:
        raise FlowError(f"{path}: Feld vorschlag fehlt.")
    proposal = (path.parent / raw).resolve()
    try:
        proposal.relative_to(ROOT.resolve())
    except ValueError as exc:
        raise FlowError(f"{path}: Vorschlag liegt außerhalb des Workspace.") from exc
    if not proposal.is_file():
        raise FlowError(f"{path}: Vorschlag nicht gefunden: {raw}")
    return proposal


def _revision(fields: dict[str, str], path: Path) -> int:
    try:
        revision = int(fields.get("revision", ""))
    except ValueError as exc:
        raise FlowError(f"{path}: revision ist keine ganze Zahl.") from exc
    if revision < 1:
        raise FlowError(f"{path}: revision muss größer als 0 sein.")
    return revision


def _assert_hash(path: Path, fields: dict[str, str]) -> Path:
    proposal = _proposal_path(path, fields)
    actual = sha256_file(proposal)
    expected = fields.get("vorschlag_sha256", "")
    if actual != expected:
        raise FlowError(
            f"{path.stem}: Der Vorschlag wurde geändert (Hash {actual[:12]}… statt "
            f"{expected[:12]}…). Erst eine neue Revision vorlegen."
        )
    return proposal


def _load(record_id: str) -> tuple[Path, dict[str, str], str]:
    path = _record_path(record_id)
    if not path.is_file():
        raise FlowError(f"Entscheidungsblatt fehlt: {path.relative_to(ROOT)}")
    fields, body = _read_document(path)
    if fields.get("typ") != "pflege-entscheidung":
        raise FlowError(f"{path}: typ muss pflege-entscheidung sein.")
    if fields.get("id") != record_id:
        raise FlowError(f"{path}: id stimmt nicht mit dem Dateinamen überein.")
    if fields.get("status") not in VALID_STATUS:
        raise FlowError(f"{path}: unbekannter Status {fields.get('status')!r}.")
    return path, fields, body


def _append_history(body: str, entry: str) -> str:
    lines = body.splitlines()
    start = next((i for i, line in enumerate(lines) if line.strip() == "## Verlauf"), None)
    if start is None:
        raise FlowError("Entscheidungsblatt hat keinen Abschnitt '## Verlauf'.")
    end = next(
        (i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")),
        len(lines),
    )
    insert_at = end
    while insert_at > start + 1 and not lines[insert_at - 1].strip():
        insert_at -= 1
    lines.insert(insert_at, "- " + " ".join(entry.split()))
    return "\n".join(lines) + "\n"


def _section_bounds(body: str, heading: str) -> tuple[int, int]:
    lines = body.splitlines()
    start = next((i for i, line in enumerate(lines) if line.strip() == heading), None)
    if start is None:
        raise FlowError(f"Entscheidungsblatt hat keinen Abschnitt {heading!r}.")
    end = next(
        (i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")),
        len(lines),
    )
    return start, end


def _section_text(body: str, heading: str) -> str:
    start, end = _section_bounds(body, heading)
    return "\n".join(body.splitlines()[start + 1:end]).strip()


def _set_open_question(body: str, text: str) -> str:
    lines = body.splitlines()
    start, end = _section_bounds(body, "## Offene Rückfrage")
    new_lines = lines[:start + 1] + ["", " ".join(text.split()), ""] + lines[end:]
    return "\n".join(new_lines) + "\n"


def _clear_open_question(body: str) -> str:
    lines = body.splitlines()
    start, end = _section_bounds(body, "## Offene Rückfrage")
    new_lines = lines[:start + 1] + [""] + lines[end:]
    return "\n".join(new_lines) + "\n"


def _today() -> str:
    return date.today().isoformat()


def _save_transition(
    path: Path, fields: dict[str, object], body: str
) -> None:
    fields["aktualisiert"] = _today()
    _write_record(path, fields, body)
    write_overview()


def _title_from_body(body: str, fallback: str) -> str:
    for line in body.splitlines():
        if line.startswith("# "):
            title = line[2:].strip()
            if title.lower().startswith("freigabe:"):
                return title.split(":", 1)[1].strip()
            return title
    return fallback


def _relative(target: Path) -> str:
    return os.path.relpath(target, OVERVIEW.parent).replace(os.sep, "/")


def _read_records() -> list[tuple[Path, dict[str, str], str]]:
    if not RECORD_DIR.is_dir():
        return []
    records = []
    for path in sorted(RECORD_DIR.glob("*.md")):
        fields, body = _read_document(path)
        records.append((path, fields, body))
    return records


def render_overview() -> str:
    """Erzeugt die stabile Einstiegsansicht für _meta/entscheidungen.md."""
    records = []
    for path in sorted(RECORD_DIR.glob("*.md")) if RECORD_DIR.is_dir() else []:
        try:
            fields, body = _read_document(path)
        except FlowError:
            continue
        records.append((path, fields, body))
    records.sort(key=lambda item: item[0].stem)
    # Anfragen ohne Entscheidungsblatt: Analyse noch ausstehend.
    sheet_ids = {path.stem for path, _, _ in records}
    requests = []
    requests_dir = ROOT / "pflege" / "anfragen"
    for req in sorted(requests_dir.glob("*.md")) if requests_dir.is_dir() else []:
        if req.stem in sheet_ids:
            continue
        try:
            req_fields, _ = _read_document(req)
        except FlowError:
            continue
        requests.append((req, req_fields))
    stand = max((fields.get("aktualisiert", "") for _, fields, _ in records), default="—")
    lines = [
        "<!-- ERZEUGT von _tools/entscheidungen.py (auch über _tools/index.py) – nicht von Hand bearbeiten. -->",
        "# Offene menschliche Entscheidungen",
        "",
        f"Stand: {stand}. Einstieg für den interaktiven Betrieb; die verbindlichen",
        "Zustände stehen in den verlinkten Entscheidungsblättern. Regeln:",
        "[Pflegevertrag](../pflege/CONTEXT.md#entscheidungsdialog).",
        "",
        "Steht hier ein Fall mit `wartet_auf_freigabe`, legt der Agent die",
        "Entscheidung aktiv vor: Link zum Entscheidungsblatt und zum Vorschlag,",
        "Kurzfassung und die Optionen **A genehmigen**, **B ablehnen**, **C Frage",
        "stellen**. Ein Dateistatus startet nichts von selbst.",
        "",
    ]
    groups = [
        (WAITING, "Freigabe ausstehend"),
        (QUESTION_OPEN, "Rückfrage offen"),
        ("freigegeben", "Freigegeben – Ausführung ausstehend"),
        ("in_anwendung", "In Anwendung"),
        ("blockiert", "Blockiert"),
    ]
    any_open = False
    for status, heading in groups:
        items = [
            item for item in records
            if item[1].get("status") == status and not item[1].get("erledigt_am")
        ]
        if not items:
            continue
        any_open = True
        lines.extend([f"## {heading}", ""])
        for path, fields, body in items:
            title = _title_from_body(body, path.stem)
            revision = fields.get("revision", "?")
            line = f"- **[{title}]({_relative(path)})** · Revision {revision}"
            try:
                line += f" · [Vorschlag]({_relative(_proposal_path(path, fields))})"
            except FlowError:
                line += " · Vorschlag nicht auflösbar"
            lines.append(line)
            if status == WAITING:
                lines.append("  - **A** genehmigen · **B** ablehnen · **C** Frage stellen")
            elif status == QUESTION_OPEN:
                lines.append("  - Der Agent beantwortet die offene Rückfrage im Blatt und legt danach erneut vor.")
            elif status in {"freigegeben", "in_anwendung"}:
                lines.append("  - Keine neue Freigabe nötig; Stufe 02 nach Vertrag fortsetzen.")
            else:
                lines.append("  - Grund und Ergebnis stehen im Entscheidungsblatt und im 02-Output.")
        lines.append("")
    if requests:
        any_open = True
        lines.extend(["## Analyse ausstehend", ""])
        for req, req_fields in requests:
            title = req_fields.get("titel", req.stem)
            lines.append(f"- **[{title}]({_relative(req)})** · eingegangen")
            lines.append("  - Der Agent legt die Analyse vor (Stufe 01), danach die Entscheidung.")
        lines.append("")
    if not any_open:
        lines.extend(["Keine offenen menschlichen Entscheidungen.", ""])
    return "\n".join(lines)


def write_overview() -> Path:
    OVERVIEW.parent.mkdir(parents=True, exist_ok=True)
    with OVERVIEW.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(render_overview())
    return OVERVIEW


def _require_status(fields: dict[str, str], expected: str, action: str) -> None:
    if fields.get("status") != expected:
        raise FlowError(
            f"{action}: Status ist {fields.get('status')!r}, erwartet {expected!r}."
        )


def record_question(record_id: str, text: str, von: str) -> str:
    text = " ".join(text.split())
    if not text:
        raise FlowError("Die Frage darf nicht leer sein.")
    path, fields, body = _load(record_id)
    _require_status(fields, WAITING, "frage")
    _assert_hash(path, fields)
    if _section_text(body, "## Offene Rückfrage"):
        raise FlowError(f"{record_id}: Es ist bereits eine Rückfrage offen.")
    body = _append_history(body, f"{_today()} — Frage ({von}): {text}")
    body = _set_open_question(body, text)
    fields["status"] = QUESTION_OPEN
    _save_transition(path, fields, body)
    return f"Rückfrage offen: {record_id}"


def record_answer(record_id: str, text: str, von: str = "Agent") -> str:
    text = " ".join(text.split())
    if not text:
        raise FlowError("Die Antwort darf nicht leer sein.")
    path, fields, body = _load(record_id)
    _require_status(fields, QUESTION_OPEN, "antwort")
    if not _section_text(body, "## Offene Rückfrage"):
        raise FlowError(f"{record_id}: Keine offene Rückfrage gefunden.")
    proposal = _proposal_path(path, fields)
    old_rev = _revision(fields, path)
    new_hash = sha256_file(proposal)
    changed = new_hash != fields.get("vorschlag_sha256")
    if changed:
        fields["revision"] = str(old_rev + 1)
        fields["vorschlag_sha256"] = new_hash
        suffix = f" (Vorschlag geändert; neue Revision {old_rev + 1})"
    else:
        suffix = ""
    body = _append_history(body, f"{_today()} — Antwort ({von}): {text}{suffix}")
    body = _clear_open_question(body)
    fields["status"] = WAITING
    _save_transition(path, fields, body)
    return f"Antwort gespeichert; {record_id} wartet erneut auf Freigabe{suffix}."


def approve(record_id: str, von: str) -> str:
    if not von.strip():
        raise FlowError("Für die Freigabe muss eine Person oder Rolle genannt sein.")
    path, fields, body = _load(record_id)
    _require_status(fields, WAITING, "freigeben")
    _assert_hash(path, fields)
    if _section_text(body, "## Offene Rückfrage"):
        raise FlowError(f"{record_id}: Eine offene Rückfrage blockiert die Freigabe.")
    revision = _revision(fields, path)
    body = _append_history(body, f"{_today()} — Freigabe ({von}), Revision {revision}")
    fields["status"] = "freigegeben"
    fields["entschieden_von"] = von
    fields["entschieden_am"] = _today()
    fields["freigegeben_fuer_revision"] = str(revision)
    _save_transition(path, fields, body)
    return f"Freigegeben für Revision {revision}: {record_id}. Stufe 02 darf starten."


def reject(record_id: str, von: str, reason: str = "") -> str:
    if not von.strip():
        raise FlowError("Für die Ablehnung muss eine Person oder Rolle genannt sein.")
    path, fields, body = _load(record_id)
    _require_status(fields, WAITING, "ablehnen")
    _assert_hash(path, fields)
    reason = " ".join(reason.split())
    entry = f"{_today()} — Abgelehnt ({von})"
    if reason:
        entry += f": {reason}"
    body = _append_history(body, entry)
    fields["status"] = "abgelehnt"
    fields["entschieden_von"] = von
    fields["entschieden_am"] = _today()
    fields["freigegeben_fuer_revision"] = ""
    _save_transition(path, fields, body)
    return f"Abgelehnt: {record_id}. Keine Wissensdatei wurde geändert."


def _manifest_path(record_id: str) -> Path:
    return MANIFEST_DIR / f"{record_id}.manifest.json"


def _tracked_files() -> dict[str, str]:
    """Hashes aller Workspace-Dateien; Dot-Ordner, Caches und Manifeste ausgenommen."""
    files: dict[str, str] = {}
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file():
            continue
        parts = path.relative_to(ROOT).parts
        if any(part.startswith(".") or part == "__pycache__" for part in parts):
            continue
        rel = "/".join(parts)
        if rel.endswith(".manifest.json"):
            continue
        files[rel] = hashlib.sha256(path.read_bytes()).hexdigest()
    return files


def _delta_patterns(proposal: Path) -> list[str]:
    """Liest die Dateinamen aus der Tabelle unter '## 4.' der Analyse (erste Spalte, in Backticks)."""
    lines = _norm_newlines(proposal.read_text(encoding="utf-8")).splitlines()
    start = next((i for i, line in enumerate(lines) if line.startswith("## 4.")), None)
    if start is None:
        raise FlowError(f"{proposal.name}: Abschnitt '## 4.' mit dem Delta fehlt.")
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    patterns: list[str] = []
    for line in lines[start + 1:end]:
        if not line.startswith("|"):
            continue
        cells = line.split("|")
        if len(cells) < 3:
            continue
        patterns.extend(token.strip() for token in re.findall(r"`([^`]+)`", cells[1]))
    return patterns


def _matches_delta(rel: str, patterns: list[str]) -> bool:
    for pattern in patterns:
        if "…" in pattern:
            if rel.startswith(pattern.split("…", 1)[0]):
                return True
        elif pattern.endswith("/"):
            if rel.startswith(pattern):
                return True
        elif rel == pattern:
            return True
    return False


def _allowed_change(rel: str, record_id: str, patterns: list[str]) -> bool:
    if rel in {f"pflege/entscheidungen/{record_id}.md", f"pflege/02_anwenden/output/{record_id}.md"}:
        return True
    if rel in GENERATED or rel.endswith("_index.md"):
        return True
    return _matches_delta(rel, patterns)


def _declared_files(result_path: Path) -> Optional[set[str]]:
    """Liest das Feld geaenderte_dateien (JSON-Liste) aus dem 02-Output; None, wenn es fehlt."""
    if not result_path.is_file():
        return None
    fields, _ = _read_document(result_path)
    raw = fields.get("geaenderte_dateien")
    if raw is None:
        return None
    try:
        values = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise FlowError(f"{result_path.name}: geaenderte_dateien ist keine JSON-Liste.") from exc
    if not isinstance(values, list) or not all(isinstance(v, str) for v in values):
        raise FlowError(f"{result_path.name}: geaenderte_dateien muss eine Liste von Pfaden sein.")
    return {v.strip() for v in values}


def _scope_findings(record_id: str, changed: list[str], patterns: list[str]) -> tuple[list[str], list[str]]:
    """Regeln für Manifeste ab Version 2. Liefert (blockierende Befunde, fremde Dateien).

    1. Jede gelistete Datei liegt im Delta oder bei den eigenen Vorgangsdateien.
    2. Jede geänderte Delta-Datei steht in geaenderte_dateien.
    3. Alles andere Geänderte ist fremd: gemeldet, aber nicht blockierend.
    """
    result_path = ROOT / "pflege" / "02_anwenden" / "output" / f"{record_id}.md"
    try:
        declared = _declared_files(result_path)
    except FlowError as exc:
        return [str(exc)], []
    if declared is None:
        return ["geaenderte_dateien fehlt im 02-Output"], []
    problems: list[str] = []
    for rel in sorted(declared):
        if not _allowed_change(rel, record_id, patterns):
            problems.append(f"gelistet, aber außerhalb des Deltas: {rel}")
    own = {f"pflege/entscheidungen/{record_id}.md", f"pflege/02_anwenden/output/{record_id}.md"}
    foreign: list[str] = []
    for rel in changed:
        if rel in declared or rel in own or rel in GENERATED or rel.endswith("_index.md"):
            continue
        if _matches_delta(rel, patterns):
            problems.append(f"Delta-Datei geändert, aber nicht gelistet: {rel}")
        else:
            foreign.append(rel)
    return problems, foreign


def _run_check() -> tuple[bool, str]:
    result = subprocess.run(
        [sys.executable, "-I", str(ROOT / "_tools" / "check.py")],
        cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    return result.returncode == 0, (result.stdout + result.stderr).strip()


def start(record_id: str) -> str:
    path, fields, body = _load(record_id)
    _require_status(fields, "freigegeben", "start")
    _assert_hash(path, fields)
    revision = _revision(fields, path)
    if str(fields.get("freigegeben_fuer_revision", "")) != str(revision):
        raise FlowError(
            f"{record_id}: Freigabe gilt für Revision "
            f"{fields.get('freigegeben_fuer_revision')!r}, aktuell ist {revision}."
        )
    body = _append_history(body, f"{_today()} — Anwendung gestartet, Revision {revision}")
    MANIFEST_DIR.mkdir(parents=True, exist_ok=True)
    manifest = {
        "id": record_id,
        "revision": revision,
        "erstellt": _today(),
        "nachkontrolle_version": 2,
        "dateien": _tracked_files(),
    }
    _manifest_path(record_id).write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    fields["status"] = "in_anwendung"
    _save_transition(path, fields, body)
    return f"In Anwendung: {record_id}, Revision {revision}."


def mark_done(record_id: str, von: str, reason: str, durch: str = "") -> str:
    """Markiert einen blockierten Fall als erledigt; Status und Revision bleiben."""
    reason = " ".join(reason.split())
    if not von.strip() or not reason:
        raise FlowError("Für die Markierung sind Name und Grund nötig.")
    path, fields, body = _load(record_id)
    _require_status(fields, "blockiert", "erledigt")
    _assert_hash(path, fields)
    if fields.get("erledigt_am"):
        raise FlowError(f"{record_id}: ist bereits als erledigt markiert.")
    if durch and (durch == record_id or not _record_path(durch).is_file()):
        raise FlowError(f"Folgefall nicht gefunden: {durch!r}")
    entry = f"{_today()} — Erledigt ({von})" + (f" durch {durch}" if durch else "") + f": {reason}"
    body = _append_history(body, entry)
    fields.update(erledigt_am=_today(), erledigt_von=von, erledigt_grund=reason, erledigt_durch=durch)
    _save_transition(path, fields, body)
    return f"Als erledigt markiert: {record_id}."


def finish(record_id: str, result: str, von: str = "Orchestrator", reason: str = "") -> str:
    path, fields, body = _load(record_id)
    _require_status(fields, "in_anwendung", "abschluss")
    _assert_hash(path, fields)
    result_path = ROOT / "pflege" / "02_anwenden" / "output" / f"{record_id}.md"
    if result == "umgesetzt":
        if not result_path.is_file():
            raise FlowError(f"02-Output fehlt: {result_path.relative_to(ROOT)}")
        result_fields, _ = _read_document(result_path)
        if result_fields.get("status") != "umgesetzt":
            raise FlowError(f"02-Output ist nicht 'umgesetzt': {result_path.relative_to(ROOT)}")
        report = ROOT / "_meta" / "check.md"
        if not report.is_file() or not report.read_text(encoding="utf-8").startswith("pass"):
            raise FlowError("_meta/check.md beginnt nicht mit 'pass'; kein Abschluss als umgesetzt.")
    entry = f"{_today()} — {result} ({von})"
    if reason.strip():
        entry += f": {' '.join(reason.split())}"
    body = _append_history(body, entry)
    fields["status"] = result
    _save_transition(path, fields, body)
    return f"Abgeschlossen: {record_id} -> {result}."


def nachkontrolle(record_id: str) -> tuple[bool, str]:
    """Automatische Nachkontrolle: Änderungen gegen das Delta, check.py und pruefen.

    Bei Erfolg wird der Fall als umgesetzt abgeschlossen, sonst als blockiert mit Grund.
    Ein menschlicher Bestätigungsschritt ist nicht vorgesehen.
    """
    path, fields, body = _load(record_id)
    _require_status(fields, "in_anwendung", "nachkontrolle")
    _assert_hash(path, fields)
    manifest_file = _manifest_path(record_id)
    if not manifest_file.is_file():
        raise FlowError(f"Manifest fehlt: {manifest_file.relative_to(ROOT)}; Stufe 02 wurde nicht über start gestartet.")
    manifest = json.loads(manifest_file.read_text(encoding="utf-8"))
    baseline = manifest.get("dateien", {})
    current = _tracked_files()
    changed = sorted(rel for rel in set(baseline) | set(current) if baseline.get(rel) != current.get(rel))
    patterns = _delta_patterns(_proposal_path(path, fields))
    foreign: list[str] = []
    if int(manifest.get("nachkontrolle_version", 1)) >= 2:
        problems, foreign = _scope_findings(record_id, changed, patterns)
    else:
        problems = []
        unexpected = [rel for rel in changed if not _allowed_change(rel, record_id, patterns)]
        if unexpected:
            problems.append("Änderungen außerhalb des Deltas: " + ", ".join(unexpected))
    ok, _output = _run_check()
    if not ok:
        problems.append("check.py schlägt fehl (siehe _meta/check.md)")
    errors = validate_all()
    if errors:
        problems.append(f"entscheidungen.py pruefen meldet {len(errors)} Fehler")
    if problems:
        reason = "; ".join(problems)
        finish(record_id, "blockiert", von="Nachkontrolle", reason=reason)
        return False, f"Nachkontrolle blockiert: {record_id}. {reason}"
    note = ("Fremde Änderungen im Arbeitsbaum (nicht blockierend): " + ", ".join(foreign)) if foreign else ""
    return True, finish(record_id, "umgesetzt", von="Nachkontrolle", reason=note)


def _stage_status(path: Path) -> str:
    fields, _ = _read_document(path)
    return fields.get("status", "")


def validate_all() -> list[str]:
    """Prüft Entscheidungsblätter und ihre Beziehung zu den Stufenoutputs."""
    errors: list[str] = []
    seen: set[str] = set()
    paths = sorted(RECORD_DIR.glob("*.md")) if RECORD_DIR.is_dir() else []
    parsed_records: list[tuple[Path, dict[str, str], str]] = []
    for path in paths:
        try:
            fields, body = _read_document(path)
        except FlowError as exc:
            errors.append(f"pflege/entscheidungen/{path.name}: {exc}")
            continue
        parsed_records.append((path, fields, body))
    for path, fields, body in parsed_records:
        rid = path.stem
        label = f"pflege/entscheidungen/{path.name}"
        seen.add(rid)
        try:
            if fields.get("typ") != "pflege-entscheidung":
                raise FlowError("typ muss pflege-entscheidung sein.")
            if fields.get("id") != rid:
                raise FlowError("id stimmt nicht mit dem Dateinamen überein.")
            status = fields.get("status", "")
            if status not in VALID_STATUS:
                raise FlowError(f"unbekannter Status {status!r}.")
            revision = _revision(fields, path)
            proposal = _proposal_path(path, fields)
            if sha256_file(proposal) != fields.get("vorschlag_sha256", ""):
                raise FlowError("vorschlag_sha256 passt nicht zum aktuellen Vorschlag.")
            if not fields.get("aktualisiert"):
                raise FlowError("aktualisiert fehlt.")
            decided = bool(fields.get("entschieden_von", "").strip()) and bool(
                fields.get("entschieden_am", "").strip()
            )
            approved_rev = fields.get("freigegeben_fuer_revision", "").strip()
            if status in {WAITING, QUESTION_OPEN}:
                if decided or approved_rev:
                    raise FlowError("wartet: Entscheidungsfelder müssen leer sein.")
            elif status == "abgelehnt":
                if not decided:
                    raise FlowError("abgelehnt braucht entschieden_von und entschieden_am.")
                if approved_rev:
                    raise FlowError("abgelehnt darf keine Freigaberevision tragen.")
            else:
                if not decided:
                    raise FlowError(f"{status} braucht entschieden_von und entschieden_am.")
                if approved_rev != str(revision):
                    raise FlowError("freigegeben_fuer_revision muss der aktuellen Revision entsprechen.")
            marks = [fields.get(key, "").strip() for key in ("erledigt_am", "erledigt_von", "erledigt_grund")]
            durch = fields.get("erledigt_durch", "").strip()
            if any(marks) or durch:
                if status != "blockiert":
                    raise FlowError("Erledigt-Markierung ist nur bei blockiert erlaubt.")
                if not all(marks):
                    raise FlowError("erledigt braucht erledigt_am, erledigt_von und erledigt_grund.")
                if durch and not _record_path(durch).is_file():
                    raise FlowError(f"erledigt_durch nennt keinen Fall: {durch!r}")
            open_question = _section_text(body, "## Offene Rückfrage")
            if status == QUESTION_OPEN and not open_question:
                raise FlowError("Rückfrage offen, aber der Abschnitt ist leer.")
            if status != QUESTION_OPEN and open_question:
                raise FlowError("Offene Rückfrage im Abschnitt, aber Status ist nicht rueckfrage_offen.")
            result_path = ROOT / "pflege" / "02_anwenden" / "output" / f"{rid}.md"
            if status == "umgesetzt":
                if not result_path.is_file() or _stage_status(result_path) != "umgesetzt":
                    raise FlowError("umgesetzt ohne 02-Output mit status: umgesetzt.")
            elif status == "blockiert":
                if result_path.is_file() and _stage_status(result_path) != "blockiert":
                    raise FlowError("blockiert, aber 02-Output trägt einen anderen Status.")
            elif status != "in_anwendung" and result_path.is_file():
                raise FlowError(f"02-Output existiert, obwohl der Fall den Status {status!r} hat.")
        except FlowError as exc:
            errors.append(f"{label}: {exc}")

    analyses = ROOT / "pflege" / "01_analyse" / "output"
    if analyses.is_dir():
        for analysis in sorted(analyses.glob("*.md")):
            if analysis.stem not in seen:
                errors.append(
                    f"pflege/entscheidungen/{analysis.stem}.md: Entscheidungsblatt "
                    "zur Analyse fehlt."
                )
    requests = ROOT / "pflege" / "anfragen"
    if requests.is_dir():
        for request in sorted(requests.glob("*.md")):
            try:
                fields, _ = _read_document(request)
            except FlowError as exc:
                errors.append(f"pflege/anfragen/{request.name}: {exc}")
                continue
            if fields.get("status") != "eingegangen":
                errors.append(
                    f"pflege/anfragen/{request.name}: status muss eingegangen sein "
                    "(unveränderlicher Eingang)."
                )
    return errors


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Pflege-Entscheidungen verwalten und prüfen."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("liste", help="erzeugt _meta/entscheidungen.md neu")
    sub.add_parser("pruefen", help="prüft Entscheidungsblätter und Übergänge")

    frage = sub.add_parser("frage", help="hält eine Rückfrage fest und sperrt die Freigabe")
    frage.add_argument("id")
    frage.add_argument("--von", default="Mensch")
    frage.add_argument("--text", required=True)

    antwort = sub.add_parser("antwort", help="beantwortet die Rückfrage")
    antwort.add_argument("id")
    antwort.add_argument("--von", default="Agent")
    antwort.add_argument("--text", required=True)

    freigeben = sub.add_parser("freigeben", help="dokumentiert die Freigabe einer Revision")
    freigeben.add_argument("id")
    freigeben.add_argument("--von", default="Mensch")

    ablehnen = sub.add_parser("ablehnen", help="dokumentiert die Ablehnung")
    ablehnen.add_argument("id")
    ablehnen.add_argument("--von", default="Mensch")
    ablehnen.add_argument("--text", default="")

    start = sub.add_parser("start", help="setzt einen freigegebenen Fall auf in_anwendung")
    start.add_argument("id")

    nachk = sub.add_parser("nachkontrolle", help="prüft die Umsetzung gegen das Delta und schließt ab")
    nachk.add_argument("id")
    abschluss = sub.add_parser("abschluss", help="schließt einen laufenden Fall ab")
    abschluss.add_argument("id")
    abschluss.add_argument("--status", choices=["umgesetzt", "blockiert"], required=True)
    abschluss.add_argument("--von", default="Orchestrator")
    abschluss.add_argument("--text", default="")
    erledigt = sub.add_parser("erledigt", help="markiert einen blockierten Fall als erledigt")
    erledigt.add_argument("id")
    erledigt.add_argument("--von", required=True)
    erledigt.add_argument("--text", required=True)
    erledigt.add_argument("--durch", default="")
    return parser


def main(argv: Optional[list[str]] = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)
    try:
        if args.command == "liste":
            target = write_overview()
            print(f"Geschrieben: {target.relative_to(ROOT)}")
            return 0
        if args.command == "pruefen":
            errors = validate_all()
            if errors:
                print(f"FAIL – {len(errors)} Fehler in pflege/entscheidungen:")
                for error in errors:
                    print(f" - {error}")
                return 1
            print(f"PASS – {len(_read_records())} Pflege-Entscheidung(en) konsistent.")
            return 0
        if args.command == "frage":
            print(record_question(args.id, args.text, args.von))
        elif args.command == "antwort":
            print(record_answer(args.id, args.text, args.von))
        elif args.command == "freigeben":
            print(approve(args.id, args.von))
        elif args.command == "ablehnen":
            print(reject(args.id, args.von, args.text))
        elif args.command == "start":
            print(start(args.id))
        elif args.command == "nachkontrolle":
            ok, message = nachkontrolle(args.id)
            print(message)
            return 0 if ok else 1
        elif args.command == "erledigt":
            print(mark_done(args.id, args.von, args.text, args.durch))
        elif args.command == "abschluss":
            print(finish(args.id, args.status, args.von, args.text))
        return 0
    except FlowError as exc:
        print(f"FEHLER: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
