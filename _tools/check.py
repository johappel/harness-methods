#!/usr/bin/env python3
"""Prüft das ICM-Wissensbundle und schreibt _meta/check.md. Nur Standardbibliothek."""

from __future__ import annotations

import json
import re
import subprocess
import importlib.util
import subprocess
import sys
from datetime import date
from pathlib import Path
from urllib.parse import unquote


# `python -I` nimmt den Skriptordner nicht in sys.path. Das Nachbarmodul wird
# deshalb explizit über seinen Dateipfad geladen.
_INDEX_PATH = Path(__file__).resolve().with_name("index.py")
_SPEC = importlib.util.spec_from_file_location("icm_index", _INDEX_PATH)
assert _SPEC is not None and _SPEC.loader is not None
_INDEX = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_INDEX)
_DECISIONS = _INDEX._DECISIONS

ROOT = _INDEX.ROOT
first_heading = _INDEX.first_heading
load_notes = _INDEX.load_notes
parse_frontmatter = _INDEX.parse_frontmatter
render_all = _INDEX.render_all
load_relations = _INDEX.load_relations
RELATION_TYPES = _INDEX.RELATION_TYPES


ERRORS: list[str] = []
NOTE_TYPES = {"sources": "source", "claims": "claim", "concepts": "concept"}
EXPECTED_STATUS = {"sources": "geprueft", "claims": "geprueft", "concepts": "aktuell"}
REQUIRED = {
    "sources": [
        "type", "key", "titel", "urheber", "datum", "quelle",
        "quelle_typ", "status", "abgerufen", "roh",
    ],
    "claims": [
        "type", "id", "titel", "status", "geprueft", "beleglage", "quellen",
    ],
    "concepts": [
        "type", "id", "titel", "cluster", "reife", "beleglage",
        "status", "aktualisiert", "quellen",
    ],
}
CLUSTERS = {"richtung", "arbeitsweise", "qualitaet", "pflege"}
REIFE = {"bewaehrt", "aufkommend", "umstritten"}
BELEGLAGE = {"stark", "mittel", "begrenzt"}


def fail(message: str) -> None:
    ERRORS.append(message)


def normalized(text: str) -> str:
    return re.sub(r"\s+", " ", text.replace("**", "").replace("__", "")).strip()


def anchor_slug(heading: str) -> str:
    slug = heading.strip().lower()
    slug = re.sub(r"[^\w\s-]", "", slug, flags=re.UNICODE)
    slug = re.sub(r"\s+", "-", slug)
    return re.sub(r"-+", "-", slug).strip("-")


def heading_anchors(path: Path) -> set[str]:
    anchors: set[str] = set()
    in_fence = False
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip().startswith(("```", "~~~")):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        match = re.match(r"^#{1,6}\s+(.+?)\s*$", line)
        if match:
            anchors.add(anchor_slug(match.group(1)))
    return anchors


def check_entry_files() -> None:
    required = [
        "AGENTS.md", "CONTEXT.md", "CLAUDE.md", "GEMINI.md",
        "_meta/schema.md", "_templates/concept.md", "_templates/source.md",
        "_templates/claim.md", "_templates/quelle-raw.md",
        "_templates/pflege-entscheidung.md",
        "_meta/beziehungen.md", "_meta/graph.jsonl", "_meta/viz.html",
        "_tools/links.py", "_tools/viz.py", "_tools/new_pflegefall.py",
        "_tools/entscheidungen.py",
        "log.md", "pflege/CONTEXT.md", "pflege/01_analyse/CONTEXT.md",
        "pflege/02_anwenden/CONTEXT.md",
        "_templates/pflege-auftrag.md", "_templates/pflege-analyse.md",
        "_templates/pflege-ergebnis.md",
        "sources/CONTEXT.md", "concepts/CONTEXT.md", "claims/CONTEXT.md",
    ]
    for relative in required:
        if not (ROOT / relative).is_file():
            fail(f"Pflichtdatei fehlt: {relative}")
    agents = ROOT / "AGENTS.md"
    if agents.is_file():
        lines = agents.read_text(encoding="utf-8").splitlines()
        if len(lines) > 60:
            fail(f"AGENTS.md hat {len(lines)} Zeilen; ICM-Obergrenze ist etwa 60.")
    for name, pointer in (("CLAUDE.md", "@AGENTS.md"), ("GEMINI.md", "@./AGENTS.md")):
        path = ROOT / name
        if path.is_file() and pointer not in path.read_text(encoding="utf-8"):
            fail(f"{name} enthält nicht den Ein-Zeilen-Zeiger {pointer}.")


def check_inputs() -> None:
    """Eingaben in CONTEXT-Dateien (links.py) gehören zum Gate; Befunde lassen es fehlschlagen."""
    result = subprocess.run(
        [sys.executable, "-I", str(ROOT / "_tools" / "links.py"), str(ROOT),
         "--skip", "sources", "--skip", "claims", "--skip", "_meta", "--skip", "pflege"],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    if result.returncode != 0:
        for line in result.stdout.splitlines():
            if line.strip() and " broken" not in line:
                fail(f"Eingabe oder Verweis nicht auffindbar (links.py): {line.strip()}")


def check_links() -> None:
    anchors_cache: dict[Path, set[str]] = {}
    link_re = re.compile(r"!?\[[^\]\n]*\]\(([^)\n]+)\)")
    for path in sorted(ROOT.rglob("*.md")):
        parts = path.relative_to(ROOT).parts
        if parts[0] in {"_templates", "_tools"}:
            continue
        text = path.read_text(encoding="utf-8")
        for match in link_re.finditer(text):
            target = match.group(1).strip()
            if target.startswith("<") and ">" in target:
                target = target[1:target.index(">")]
            elif ' "' in target:
                target = target.split(' "', 1)[0]
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path_part, separator, anchor = target.partition("#")
            resolved = (path.parent / unquote(path_part)).resolve() if path_part else path.resolve()
            try:
                resolved.relative_to(ROOT.resolve())
            except ValueError:
                fail(f"Link verlässt den Workspace: {path.relative_to(ROOT)} -> {target}")
                continue
            if not resolved.exists():
                fail(f"Toter Link in {path.relative_to(ROOT)}: {target}")
                continue
            if separator and anchor and resolved.is_file() and resolved.suffix == ".md":
                if resolved not in anchors_cache:
                    anchors_cache[resolved] = heading_anchors(resolved)
                if unquote(anchor) not in anchors_cache[resolved]:
                    fail(
                        f"Toter Anker in {path.relative_to(ROOT)}: {target}"
                    )


def extract_blockquotes(text: str) -> list[str]:
    quotes: list[str] = []
    buffer: list[str] = []
    in_fence = False
    for line in text.splitlines():
        if line.strip().startswith(("```", "~~~")):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        stripped = line.lstrip()
        if stripped.startswith(">"):
            content = stripped[1:].strip()
            if not content:
                if buffer:
                    quotes.append(" ".join(buffer))
                    buffer = []
            elif not content.startswith(("—", "Quelle:")):
                buffer.append(content)
        else:
            if buffer:
                quotes.append(" ".join(buffer))
                buffer = []
    if buffer:
        quotes.append(" ".join(buffer))
    return quotes


def check_notes() -> tuple[int, int]:
    source_keys: set[str] = set()
    for path, fm, _ in load_notes("sources"):
        source_keys.add(path.stem)
    published = 0
    quote_count = 0
    for shelf in ("sources", "claims", "concepts"):
        notes = load_notes(shelf)
        if not notes:
            fail(f"Regal {shelf} enthält keine Notizen.")
        for path, fm, text in notes:
            relative = path.relative_to(ROOT)
            for field in REQUIRED[shelf]:
                if field not in fm or fm[field] in ("", [], None):
                    fail(f"{relative}: Pflichtfeld fehlt oder ist leer: {field}")
            if fm.get("type") != NOTE_TYPES[shelf]:
                fail(f"{relative}: type muss {NOTE_TYPES[shelf]} sein.")
            if fm.get("status") == "stub":
                fail(f"{relative}: Veröffentlichung mit status: stub.")
            elif fm.get("status") != EXPECTED_STATUS[shelf]:
                fail(f"{relative}: status muss {EXPECTED_STATUS[shelf]} sein.")
            else:
                published += 1
            if not first_heading(text):
                fail(f"{relative}: H1 fehlt.")
            if not fm.get("titel"):
                fail(f"{relative}: titel fehlt.")
            sources = fm.get("quellen", [])
            if shelf in {"claims", "concepts"}:
                if not isinstance(sources, list) or not sources:
                    fail(f"{relative}: quellen muss eine nichtleere Liste sein.")
                else:
                    for key in sources:
                        if key not in source_keys:
                            fail(f"{relative}: unbekannter Source-Key {key}.")
            if shelf == "sources":
                if fm.get("key") != path.stem:
                    fail(f"{relative}: key stimmt nicht mit dem Dateinamen überein.")
                raw_rel = fm.get("roh", "")
                if not raw_rel or not (ROOT / "sources" / raw_rel).is_file():
                    fail(f"{relative}: roh verweist auf keinen vorhandenen Rohauszug.")
            elif shelf == "concepts":
                if not re.fullmatch(r"\d{2}_[a-z0-9-]+\.md", path.name):
                    fail(f"{relative}: Dateiname folgt nicht NN_slug.md.")
                expected_id = path.stem.split("_", 1)[1]
                if fm.get("id") != expected_id:
                    fail(f"{relative}: id muss {expected_id} sein.")
                if fm.get("cluster") not in CLUSTERS:
                    fail(f"{relative}: unbekannter cluster {fm.get('cluster')}.")
                if fm.get("reife") not in REIFE:
                    fail(f"{relative}: unbekannte reife {fm.get('reife')}.")
                if fm.get("beleglage") not in BELEGLAGE:
                    fail(f"{relative}: unbekannte beleglage {fm.get('beleglage')}.")
            elif shelf == "claims":
                if fm.get("id") != path.stem:
                    fail(f"{relative}: id stimmt nicht mit dem Dateinamen überein.")
                if fm.get("beleglage") not in BELEGLAGE:
                    fail(f"{relative}: unbekannte beleglage {fm.get('beleglage')}.")
                raw_text = "\n".join(
                    (ROOT / "sources" / "raw" / f"{key}.md").read_text(encoding="utf-8")
                    for key in sources
                    if (ROOT / "sources" / "raw" / f"{key}.md").is_file()
                )
                quotes = extract_blockquotes(text)
                if not quotes:
                    fail(f"{relative}: Claim enthält kein Blockzitat als Beleg.")
                for quote in quotes:
                    quote_count += 1
                    if normalized(quote) not in normalized(raw_text):
                        fail(
                            f"{relative}: Zitat nicht im Rohauszug gefunden: "
                            f"{quote[:100]}…"
                        )
    return published, quote_count


def check_indexes() -> None:
    for relative, expected in render_all().items():
        target = ROOT / relative
        if not target.is_file():
            fail(f"Katalog fehlt: {relative}")
        elif target.read_text(encoding="utf-8") != expected:
            fail(f"Katalog veraltet: {relative} – python -I _tools/index.py ausführen.")


def check_relations() -> int:
    """Prüft das typisierte Register und seinen Abgleich mit den Konzept-IDs."""
    register = ROOT / "_meta" / "beziehungen.md"
    if not register.is_file():
        return 0
    fm, text = parse_frontmatter(register)
    if fm.get("type") != "relation-register":
        fail("_meta/beziehungen.md: type muss relation-register sein.")
    if fm.get("status") != "aktuell":
        fail("_meta/beziehungen.md: status muss aktuell sein.")
    concept_ids = {
        str(note_fm.get("id")) for _, note_fm, _ in load_notes("concepts")
    }
    relations = load_relations()
    if not relations:
        fail("Beziehungsregister enthält keine lesbaren Beziehungen.")
        return 0
    seen: set[tuple] = set()
    covered: set[str] = set()
    for line_number, relation in enumerate(relations, start=1):
        von, typ, nach, warum = (
            relation["von"], relation["typ"], relation["nach"], relation["warum"],
        )
        label = f"Beziehung {line_number} ({von} {typ} {nach})"
        if von not in concept_ids:
            fail(f"{label}: unbekanntes Konzept {von}.")
        if nach not in concept_ids:
            fail(f"{label}: unbekanntes Konzept {nach}.")
        if von == nach:
            fail(f"{label}: Selbstbeziehung ist nicht erlaubt.")
        if typ not in RELATION_TYPES:
            fail(f"{label}: unbekannter Typ {typ}.")
        if not warum.strip():
            fail(f"{label}: Begründung fehlt.")
        unique_key = (
            tuple(sorted((von, nach))) + (typ,) if typ == "spannt" else (von, typ, nach)
        )
        if unique_key in seen:
            fail(f"{label}: doppelte Beziehung.")
        seen.add(unique_key)
        covered.update((von, nach))
    missing = sorted(concept_ids - covered)
    if missing:
        fail("Konzepte ohne Beziehung im Register: " + ", ".join(missing))
    for typ in RELATION_TYPES:
        if not any(relation["typ"] == typ for relation in relations):
            fail(f"Beziehungstyp ohne Eintrag: {typ}")

    # Eine Tabelle mit Tippfehler in Spalte 1/2/3 würde vom Zeilenmuster still
    # übersprungen. Deshalb werden die Datenzeilen im Abschnitt separat gezählt.
    in_section = False
    table_rows = 0
    for line in text.splitlines():
        if line.strip() == "## Beziehungen":
            in_section = True
            continue
        if in_section and line.startswith("## "):
            break
        if not in_section or not line.strip().startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if cells[:2] == ["Von", "Typ"]:
            continue
        if all(set(cell) <= set("-: ") for cell in cells):
            continue
        table_rows += 1
    if table_rows != len(relations):
        fail(
            f"Beziehungsregister: {table_rows} Tabellenzeilen, aber {len(relations)} "
            "lesbare Beziehungen – vermutlich ein Tippfehler in einer ID oder einem Typ."
        )
    return len(relations)


def check_graph_current(graph: Path) -> None:
    """Erzeugt den Linkgraphen neu und vergleicht ihn mit dem gespeicherten."""
    # Die Probe liegt neben dem Original, weil der Wurzelpfad relativ dazu ist.
    probe = graph.with_name(".graph-check.tmp")
    try:
        subprocess.run(
            [sys.executable, "-I", str(ROOT / "_tools" / "links.py"), str(ROOT),
             "--skip", "sources", "--skip", "claims", "--skip", "_meta", "--skip", "pflege",
             "--graph", str(probe)],
            capture_output=True,
        )
        if not probe.is_file():
            fail("ICM-Linkgraph konnte zum Vergleich nicht erzeugt werden.")
        elif probe.read_text(encoding="utf-8") != graph.read_text(encoding="utf-8"):
            fail(
                "ICM-Linkgraph veraltet: `_tools/links.py --skip sources --skip claims "
                "--skip _meta --skip pflege --graph _meta/graph.jsonl` neu ausführen."
            )
    finally:
        probe.unlink(missing_ok=True)


def check_structural_graph() -> int:
    """Vergleicht den mit links.py erzeugten Linkgraphen mit den Konzeptdateien."""
    graph = ROOT / "_meta" / "graph.jsonl"
    if not graph.is_file():
        return 0
    nodes: set[str] = set()
    edges: list[tuple[str, str]] = []
    try:
        for line in graph.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            item = json.loads(line)
            if "node" in item:
                nodes.add(str(item["node"]))
            elif "edge" in item:
                source, target = item["edge"]
                edges.append((str(source), str(target)))
    except (ValueError, KeyError, TypeError) as exc:
        fail(f"_meta/graph.jsonl nicht lesbar: {exc}")
        return 0
    check_graph_current(graph)
    concept_files = {
        path.relative_to(ROOT).as_posix() for path, _, _ in load_notes("concepts")
    }
    missing = sorted(concept_files - nodes)
    if missing:
        fail(
            "ICM-Linkgraph veraltet – Konzepte fehlen: " + ", ".join(missing)
            + ". `_tools/links.py --skip sources --skip claims --skip _meta --skip pflege "
            "--graph _meta/graph.jsonl` neu ausführen."
        )
    degree: dict[str, int] = {}
    for source, target in edges:
        degree[source] = degree.get(source, 0) + 1
        degree[target] = degree.get(target, 0) + 1
    isolated = sorted(name for name in concept_files if degree.get(name, 0) == 0)
    if isolated:
        fail("Konzepte ohne Link im ICM-Linkgraphen: " + ", ".join(isolated))
    return len(concept_files & nodes)


def write_report(
    published: int, quote_count: int, relation_count: int, structural_count: int
) -> None:
    report = ROOT / "_meta" / "check.md"
    stamp = date.today().isoformat()
    if not ERRORS:
        lines = [
            "pass",
            "",
            f"Geprüft am {stamp} durch `_tools/check.py`.",
            f"{published} veröffentlichte Notizen, {quote_count} geprüfte Blockzitate, "
            f"{relation_count} typisierte Beziehungen, {structural_count} Konzeptknoten "
            "im ICM-Linkgraphen, 0 Fehler.",
            "",
            "Geprüft wurden Pflichtfelder, Statuswerte, Querverweise, relative Links",
            "und Anker, Blockzitate gegen Rohauszüge, Index- und Visualisierungsgleichheit,",
            "das Beziehungsregister, der Abgleich des ICM-Linkgraphen mit den Konzepten,",
            "die Pflege-Entscheidungen samt Revisionsbindung sowie die Länge von",
            "`AGENTS.md`. Die inhaltliche Fairness der Paraphrasen",
            "und Beziehungsbegründungen prüft zusätzlich eine Person (siehe Regalverträge).",
            "",
        ]
    else:
        lines = [
            f"fail: {ERRORS[0]}",
            "",
            f"Geprüft am {stamp} durch `_tools/check.py`: {len(ERRORS)} Fehler.",
            "",
            *[f"- {message}" for message in ERRORS],
            "",
        ]
    with report.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write("\n".join(lines))


def main() -> int:
    check_entry_files()
    check_links()
    check_inputs()
    published, quote_count = check_notes()
    relation_count = check_relations()
    structural_count = check_structural_graph()
    check_indexes()
    for message in _DECISIONS.validate_all():
        fail(message)
    write_report(published, quote_count, relation_count, structural_count)
    if ERRORS:
        print(f"FAIL – {len(ERRORS)} Fehler (siehe _meta/check.md)")
        for message in ERRORS:
            print(f" - {message}")
        return 1
    print(
        f"PASS – {published} veröffentlichte Notizen, "
        f"{quote_count} Blockzitate, {relation_count} typisierte Beziehungen und "
        f"{structural_count} Konzeptknoten im Linkgraphen geprüft, 0 Fehler."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
