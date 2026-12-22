#!/usr/bin/env python3
"""Erzeugt Kataloge und Beziehungsvisualisierung. Nur Standardbibliothek."""

from __future__ import annotations

import html
import importlib.util
import json
import re
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
_DECISIONS_PATH = Path(__file__).resolve().with_name("entscheidungen.py")
_DECISIONS_SPEC = importlib.util.spec_from_file_location("icm_entscheidungen", _DECISIONS_PATH)
assert _DECISIONS_SPEC is not None and _DECISIONS_SPEC.loader is not None
_DECISIONS = importlib.util.module_from_spec(_DECISIONS_SPEC)
_DECISIONS_SPEC.loader.exec_module(_DECISIONS)
SHELVES = ("sources", "claims", "concepts")
SHELF_TITLES = {"sources": "Quellen", "claims": "Claims", "concepts": "Konzepte"}
RELATION_ORDER = ("baut_auf", "bedacht_in", "verstaerkt", "spannt")
RELATION_TYPES = {
    "baut_auf": {
        "short": "baut auf",
        "label": "baut auf",
        "inverse": "wird vorausgesetzt von",
        "color": "#2563eb",
        "arrow": True,
        "dash": "",
    },
    "bedacht_in": {
        "short": "bedacht in",
        "label": "wird bedacht in",
        "inverse": "wird bedacht von",
        "color": "#0d9488",
        "arrow": True,
        "dash": "2 7",
    },
    "verstaerkt": {
        "short": "verstärkt",
        "label": "verstärkt",
        "inverse": "wird verstärkt von",
        "color": "#65a30d",
        "arrow": True,
        "dash": "10 5",
    },
    "spannt": {
        "short": "Spannung",
        "label": "steht in Spannung mit",
        "inverse": "steht in Spannung mit",
        "color": "#d97706",
        "arrow": False,
        "dash": "5 6",
    },
}
CLUSTER_STYLE = {
    "richtung": {
        "label": "Richtung", "fill": "#eef4ff", "stroke": "#c7d8f7", "accent": "#2563eb",
    },
    "arbeitsweise": {
        "label": "Arbeitsweise", "fill": "#eff8f2", "stroke": "#c5e3cf", "accent": "#16803c",
    },
    "qualitaet": {
        "label": "Qualität", "fill": "#fff6ec", "stroke": "#f0d7ba", "accent": "#c2610c",
    },
    "pflege": {
        "label": "Pflege", "fill": "#f6f1ff", "stroke": "#d8c9f3", "accent": "#7c3aed",
    },
}
NODE_LABELS = {
    "produktabsicht": ["Produktabsicht"],
    "spec-first": ["Spec-first"],
    "kontext-kuratierung": ["Kontext-", "Kuratierung"],
    "repo-als-gedaechtnis": ["Repository-", "Gedächtnis"],
    "kleine-batches": ["Kleine Batches"],
    "architektur-invarianten": ["Architektur-", "Invarianten"],
    "autonomiestufen": ["Autonomiestufen"],
    "ausfuehrbare-pruefungen": ["Ausführbare", "Prüfungen"],
    "deterministische-leitplanken": ["Deterministische", "Leitplanken"],
    "sicherheit-als-pflichtpruefung": ["Sicherheit als", "Pflichtprüfung"],
    "menschliche-verantwortung": ["Menschliche", "Verantwortung"],
    "pflege-durch-reparatur": ["Pflege &", "Aufräumen"],
    "wirkung-statt-output": ["Wirkung statt", "Output"],
    "graph-orchestrierung": ["Graph-", "Orchestrierung"],
    "agenten-schwaerme": ["Agenten-", "Schwärme"],
    "interpretable-context-methodology": ["ICM –", "Kontextmethodik"],
    "llm-wiki": ["LLM-Wiki"],
    "skills-as-folders": ["Skills-as-", "Folders"],
    "agenten-teams": ["Agenten-Teams &", "Übergaben"],
}
CARD_W, CARD_H = 184, 48
COL_GAP, ROW_GAP, DUMMY_H, PAD_X, HEAD_H = 40, 12, 12, 16, 34
RELATION_LINE = re.compile(
    r"^\|\s*([a-z0-9-]+)\s*\|\s*(baut_auf|bedacht_in|verstaerkt|spannt)"
    r"\s*\|\s*([a-z0-9-]+)\s*\|\s*(.+?)\s*\|\s*$"
)


def _clean(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def parse_frontmatter(path: Path) -> tuple[dict, str]:
    """Liest einfache YAML-Felder (Skalar oder Inline-Liste) aus einer Notiz."""
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    data: dict = {}
    if not lines or lines[0].strip() != "---":
        return data, text
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        return data, text
    for line in lines[1:end]:
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or ":" not in line:
            continue
        key, raw = line.split(":", 1)
        key, raw = key.strip(), raw.strip()
        if raw.startswith("[") and raw.endswith("]"):
            data[key] = [
                _clean(part)
                for part in raw[1:-1].split(",")
                if part.strip()
            ]
        else:
            data[key] = _clean(raw)
    return data, text


def first_heading(text: str) -> str:
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return ""


def load_notes(shelf: str) -> list[tuple[Path, dict, str]]:
    """Lädt die Notizen eines Regals, ohne Vertrag und Katalog."""
    folder = ROOT / shelf
    notes = []
    for path in sorted(folder.glob("*.md")):
        if path.name in {"CONTEXT.md", "_index.md"}:
            continue
        fm, text = parse_frontmatter(path)
        notes.append((path, fm, text))
    return notes


def load_relations() -> list[dict]:
    """Liest die typisierten Zeilen aus dem Beziehungsregister."""
    path = ROOT / "_meta" / "beziehungen.md"
    if not path.is_file():
        return []
    relations = []
    for line in path.read_text(encoding="utf-8").splitlines():
        match = RELATION_LINE.match(line)
        if match:
            von, typ, nach, warum = match.groups()
            relations.append({"von": von, "typ": typ, "nach": nach, "warum": warum})
    return relations


def _concept_payload() -> list[dict]:
    result = []
    for path, fm, _ in load_notes("concepts"):
        cid = fm.get("id") or path.stem.split("_", 1)[-1]
        label_lines = NODE_LABELS.get(cid)
        if not label_lines:
            title = str(fm.get("titel", cid)).split(" – ", 1)[0]
            label_lines = [title]
        cluster = str(fm.get("cluster", ""))
        short = label_lines[0]
        for part in label_lines[1:]:
            short += part if short.endswith("-") else " " + part
        result.append(
            {
                "id": cid,
                "nr": path.stem.split("_", 1)[0],
                "title": str(fm.get("titel", cid)),
                "short": short,
                "labelLines": label_lines,
                "cluster": cluster,
                "clusterLabel": CLUSTER_STYLE.get(cluster, {}).get("label", cluster),
                "file": path.name,
            }
        )
    return result


def _relation_payload() -> list[dict]:
    result = []
    for index, relation in enumerate(load_relations()):
        info = RELATION_TYPES.get(relation["typ"], RELATION_TYPES["baut_auf"])
        result.append(
            {
                "index": index,
                "from": relation["von"],
                "to": relation["nach"],
                "type": relation["typ"],
                "typeLabel": info["short"],
                "label": info["label"],
                "inverse": info["inverse"],
                "why": relation["warum"],
            }
        )
    return result


def _esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def _layers(ids: list[str], edges: list[tuple[str, str]]) -> dict[str, int]:
    """Stufe eines Konzepts = längste Kette von Grundlagen darunter."""
    level = {cid: 0 for cid in ids}
    for _ in ids:  # begrenzt die Durchläufe auch bei einem Zyklus
        for upper, base in edges:
            level[upper] = max(level[upper], level[base] + 1)
    return level


def _layout(concepts: list[dict], edges: list[tuple[str, str]]):
    """Spalten je Stufe; lange Kanten bekommen Platzhalter, damit sie keine Karte queren."""
    ids = [concept["id"] for concept in concepts]
    level = _layers(ids, edges)
    columns: list[list[str]] = [[] for _ in range(max(level.values(), default=0) + 1)]
    for cid in ids:
        columns[level[cid]].append(cid)
    chains, links = [], []
    for number, (upper, base) in enumerate(edges):
        chain = [base]
        for col in range(level[base] + 1, level[upper]):
            dummy = f"~{number}-{col}"
            columns[col].append(dummy)
            chain.append(dummy)
        chain.append(upper)
        chains.append(chain)
        links.extend(zip(chain, chain[1:]))

    def height(item: str) -> int:
        return DUMMY_H if item.startswith("~") else CARD_H

    def total(column: list[str]) -> int:
        return sum(height(i) for i in column) + ROW_GAP * max(len(column) - 1, 0)

    full = max((total(c) for c in columns), default=CARD_H)
    y: dict[str, float] = {}

    def place(column: list[str]) -> None:
        cursor = HEAD_H + (full - total(column)) / 2
        for item in column:
            y[item] = cursor + height(item) / 2
            cursor += height(item) + ROW_GAP

    for column in columns:
        place(column)
    # Schwerpunktverfahren gegen Kreuzungen, abwechselnd in beide Richtungen.
    for sweep in range(8):
        forward = sweep % 2 == 0
        order = range(1, len(columns)) if forward else range(len(columns) - 2, -1, -1)
        for col in order:
            def weight(item: str) -> float:
                near = [y[a] for a, b in links if b == item] if forward else [y[b] for a, b in links if a == item]
                return sum(near) / len(near) if near else y[item]

            columns[col].sort(key=weight)
            place(columns[col])
    x = {item: PAD_X + col * (CARD_W + COL_GAP) for col, column in enumerate(columns) for item in column}
    width = PAD_X * 2 + len(columns) * CARD_W + (len(columns) - 1) * COL_GAP
    return x, y, chains, width, int(full + HEAD_H + 12), len(columns)


def _svg_style() -> str:
    return """<style>
    #graph { font-family: "Segoe UI", system-ui, -apple-system, sans-serif; }
    .col-label { font-size: 12.5px; fill: #5b6778; }
    .node { cursor: pointer; outline: none; }
    .node-card { fill: #fff; stroke: #d3d9e3; }
    .node:hover .node-card, .node:focus-visible .node-card, .node.is-selected .node-card { stroke: #17202e; stroke-width: 2; }
    .node-nr { font-size: 12px; font-weight: 700; }
    .node-label { font-size: 13px; font-weight: 600; fill: #17202e; }
    .edge { fill: none; stroke: #9aa8bd; stroke-width: 1.5; }
    .edge-hit { fill: none; stroke: transparent; stroke-width: 11; cursor: pointer; }
    .edge-group:hover .edge, .edge-group.is-active .edge { stroke: #2563eb; stroke-width: 2.6; }
    #graph.has-focus .node.is-dim { opacity: .3; }
    #graph.has-focus .edge-group:not(.is-active) .edge { opacity: .18; }
    </style>"""


def render_relations_svg() -> str:
    """Erzeugt das Stufenbild der „baut auf“-Beziehungen."""
    concepts = _concept_payload()
    relations = load_relations()
    by_id = {concept["id"]: concept for concept in concepts}
    built = [(i, r) for i, r in enumerate(relations) if r["typ"] == "baut_auf"]
    x, y, chains, width, height, column_count = _layout(
        concepts, [(r["von"], r["nach"]) for _, r in built]
    )
    parts = [
        f'<svg id="graph" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        'role="group" aria-labelledby="graph-title graph-desc">',
        '<title id="graph-title">Welches Konzept auf welchem aufbaut</title>',
        f'<desc id="graph-desc">{len(concepts)} Konzepte in {column_count} Stufen, {len(built)} Beziehungen „baut auf“. '
        "Grundlagen stehen links, Pfeile zeigen auf die Grundlage.</desc>",
        _svg_style(),
        '<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" '
        'markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="#7b8aa3"/></marker></defs>',
        f'<text class="col-label" x="{PAD_X}" y="18">Grundlagen</text>',
        f'<text class="col-label" x="{width - PAD_X}" y="18" text-anchor="end">baut darauf auf →</text>',
    ]

    # Anschlüsse je Kartenseite auffächern, damit Pfeilspitzen nicht übereinanderliegen.
    ports: dict[tuple[str, str], list[tuple[float, int]]] = {}
    for n, chain in enumerate(chains):
        ports.setdefault((chain[0], "out"), []).append((y[chain[1]], n))
        ports.setdefault((chain[-1], "in"), []).append((y[chain[-2]], n))

    def port(cid: str, side: str, n: int) -> float:
        order = [number for _, number in sorted(ports[(cid, side)])]
        step = min(9.0, (CARD_H - 14) / max(len(order) - 1, 1))
        return y[cid] + (order.index(n) - (len(order) - 1) / 2) * step

    for n, (chain, (index, relation)) in enumerate(zip(chains, built)):
        # Gezeichnet von der aufbauenden Karte (rechts) zur Grundlage (links).
        px, py = x[chain[-1]], port(chain[-1], "in", n)
        d = f"M{px:.1f},{py:.1f}"
        for item in reversed(chain[1:-1]):
            d += f" C{px - COL_GAP / 2:.1f},{py:.1f} {x[item] + CARD_W + COL_GAP / 2:.1f},{y[item]:.1f} {x[item] + CARD_W:.1f},{y[item]:.1f}"
            px, py = x[item], y[item]
            d += f" L{px:.1f},{py:.1f}"
        ex, ey = x[chain[0]] + CARD_W + 1, port(chain[0], "out", n)
        d += f" C{px - COL_GAP / 2:.1f},{py:.1f} {ex + COL_GAP / 2:.1f},{ey:.1f} {ex:.1f},{ey:.1f}"
        title = (
            f'{by_id[relation["von"]]["short"]} baut auf {by_id[relation["nach"]]["short"]} – {relation["warum"]}'
        )
        parts.append(
            f'<g class="edge-group" data-edge="{index}"><path class="edge" d="{d}" marker-end="url(#arrow)"/>'
            f'<path class="edge-hit" d="{d}"/><title>{_esc(title)}</title></g>'
        )

    for concept in concepts:
        cid = concept["id"]
        accent = CLUSTER_STYLE.get(concept["cluster"], CLUSTER_STYLE["qualitaet"])["accent"]
        lines = concept["labelLines"]
        spans = "".join(
            f'<tspan x="38" y="{CARD_H / 2 + 4.5 + (i - (len(lines) - 1) / 2) * 16:.1f}">{_esc(line)}</tspan>'
            for i, line in enumerate(lines)
        )
        parts.append(
            f'<g class="node" data-node="{cid}" transform="translate({x[cid]},{y[cid] - CARD_H / 2:.1f})" tabindex="0" role="button" '
            f'aria-label="{_esc(concept["nr"] + " " + concept["short"] + ", Cluster " + concept["clusterLabel"])}">'
            f'<title>{_esc(concept["title"])}</title>'
            f'<rect class="node-card" width="{CARD_W}" height="{CARD_H}" rx="8"/>'
            f'<rect x="6" y="8" width="4" height="{CARD_H - 16}" rx="2" fill="{accent}"/>'
            f'<text class="node-nr" x="17" y="{CARD_H / 2 + 4.5:.1f}" fill="{accent}">{_esc(concept["nr"])}</text>'
            f'<text class="node-label">{spans}</text></g>'
        )
    parts.append("</svg>")
    return "\n".join(parts)


def _concept_button(concept: dict) -> str:
    accent = CLUSTER_STYLE.get(concept["cluster"], CLUSTER_STYLE["qualitaet"])["accent"]
    return (
        f'<button type="button" class="chip" data-node="{concept["id"]}" style="--c:{accent}">'
        f'<b>{_esc(concept["nr"])}</b> {_esc(concept["short"])}</button>'
    )


def _matrix_html(concepts: list[dict], relations: list[dict]) -> str:
    """„bedacht in“ als Tabelle: Zeile = Konzept, Spalte = Querschnittsanliegen."""
    by_id = {c["id"]: c for c in concepts}
    cells = {(r["to"], r["from"]): r for r in relations if r["type"] == "bedacht_in"}
    counts = Counter(source for _, source in cells)
    sources = sorted(counts, key=lambda s: (-counts[s], by_id[s]["nr"]))
    targets = sorted({target for target, _ in cells}, key=lambda t: by_id[t]["nr"])
    head = "".join(f'<th scope="col">{_concept_button(by_id[s])}</th>' for s in sources)
    rows = []
    for target in targets:
        row = [f'<th scope="row">{_concept_button(by_id[target])}</th>']
        for source in sources:
            relation = cells.get((target, source))
            if relation is None:
                row.append("<td></td>")
                continue
            label = f'{by_id[source]["short"]} wird bedacht in {by_id[target]["short"]}'
            row.append(
                f'<td><button type="button" class="dot" data-edge="{relation["index"]}" '
                f'aria-label="{_esc(label)}" title="{_esc(relation["why"])}"></button></td>'
            )
        rows.append("<tr>" + "".join(row) + "</tr>")
    return (
        '<table><thead><tr><th scope="col" class="corner">wird bedacht in</th>'
        + head + "</tr></thead><tbody>" + "".join(rows) + "</tbody></table>"
    )


def _pairs_html(concepts: list[dict], relations: list[dict], typ: str) -> str:
    by_id = {c["id"]: c for c in concepts}
    symbol = "↔" if typ == "spannt" else "→"
    items = []
    for r in relations:
        if r["type"] != typ:
            continue
        label = f'{by_id[r["from"]]["short"]} {r["label"]} {by_id[r["to"]]["short"]}'
        items.append(
            f'<li>{_concept_button(by_id[r["from"]])}'
            f'<button type="button" class="link" data-edge="{r["index"]}" aria-label="{_esc(label)}" '
            f'title="{_esc(r["why"])}">{symbol}</button>{_concept_button(by_id[r["to"]])}</li>'
        )
    return '<ul class="pairs">' + "".join(items) + "</ul>"


HTML_TEMPLATE = """<!doctype html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Inhaltliche Beziehungen – KI-gestützte Softwareentwicklung</title>
  <style>
    :root { --bg: #eef1f5; --paper: #fff; --ink: #17202e; --muted: #5b6778; --line: #dbe0e8;
      --blue: #2563eb; --teal: #0f766e; --green: #4d7c0f; --orange: #b45309; }
    * { box-sizing: border-box; }
    body { margin: 0; color: var(--ink); background: var(--bg); font: 14px/1.5 "Segoe UI", system-ui, sans-serif; }
    button { font: inherit; color: inherit; cursor: pointer; }
    button:focus-visible, a:focus-visible { outline: 2px solid var(--blue); outline-offset: 2px; }
    .page { max-width: 1540px; margin: 0 auto; padding: 24px 20px 40px; }
    h1 { font-size: 28px; line-height: 1.2; letter-spacing: -.02em; margin: 0 0 4px; }
    header p { color: var(--muted); margin: 0 0 18px; max-width: 76ch; }
    .layout { display: grid; grid-template-columns: minmax(0, 1fr) 360px; gap: 16px; align-items: start; }
    section, .panel { background: var(--paper); border: 1px solid var(--line); border-radius: 10px; padding: 18px; }
    section { margin-bottom: 16px; }
    h2 { font-size: 18px; line-height: 1.3; margin: 0; }
    section > p { color: var(--muted); margin: 2px 0 14px; max-width: 76ch; }
    .scroll { overflow-x: auto; }
    .scroll svg { display: block; width: 100%; min-width: 860px; height: auto; }
    .legend { display: flex; flex-wrap: wrap; gap: 4px 16px; margin: 12px 0 0; color: var(--muted); font-size: 12.5px; }
    .legend span::before { content: ""; display: inline-block; width: 4px; height: 12px; border-radius: 2px; background: var(--c); margin-right: 6px; vertical-align: -1px; }
    .chip { border: 0; border-left: 4px solid var(--c); background: none; padding: 2px 6px 2px 8px; text-align: left; line-height: 1.35; font-size: 13px; border-radius: 2px; }
    .chip b { color: var(--c); font-size: 12px; margin-right: 3px; }
    .chip:hover { background: #f1f4f8; }
    .chip.is-selected { background: var(--ink); color: #fff; }
    .chip.is-selected b { color: #fff; }
    table { border-collapse: collapse; width: 100%; min-width: 680px; }
    th, td { border-bottom: 1px solid var(--line); padding: 3px 6px; }
    th { font-weight: 500; text-align: left; }
    thead th { vertical-align: bottom; width: 14%; }
    thead th.corner { width: 30%; color: var(--muted); font-size: 12.5px; }
    td { text-align: center; }
    tbody tr:hover { background: #f7f9fb; }
    .dot { width: 26px; height: 26px; border: 0; background: none; padding: 0; position: relative; }
    .dot::after { content: ""; position: absolute; inset: 7px; border-radius: 50%; background: var(--teal); }
    .dot:hover::after { inset: 5px; }
    .dot.is-active::after { inset: 4px; background: var(--ink); }
    .two { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(440px, 100%), 1fr)); gap: 16px; }
    .two section { margin: 0; }
    .pairs { list-style: none; margin: 0; padding: 0; }
    .pairs li { display: grid; grid-template-columns: 1fr 40px 1fr; align-items: center; border-bottom: 1px solid var(--line); padding: 4px 0; }
    .link { border: 0; background: none; font-weight: 700; font-size: 17px; border-radius: 4px; color: var(--c); }
    .v { --c: var(--green); } .s { --c: var(--orange); }
    .pairs .chip { justify-self: start; }
    .link.is-active { background: var(--ink); color: #fff; }
    .has-focus .is-dim { opacity: .35; }
    .panel { position: sticky; top: 16px; max-height: calc(100vh - 32px); overflow: auto; }
    .panel h2 { margin-bottom: 6px; }
    .panel h3 { font-size: 14px; margin: 18px 0 6px; }
    .panel p { margin: 0 0 8px; }
    .muted { color: var(--muted); font-size: 13px; }
    .panel a { color: var(--blue); }
    .clear { border: 1px solid var(--line); background: var(--paper); border-radius: 6px; padding: 4px 10px; margin: 6px 0; font-size: 13px; }
    .rels { list-style: none; margin: 0; padding: 0; }
    .rels li { border-bottom: 1px solid var(--line); padding: 8px 0; }
    .kind { display: block; font-size: 12px; font-weight: 700; margin-bottom: 2px; }
    .baut_auf { color: var(--blue); } .bedacht_in { color: var(--teal); }
    .verstaerkt { color: var(--green); } .spannt { color: var(--orange); }
    .why { color: var(--muted); font-size: 13px; margin: 4px 0 0 !important; }
    @media (max-width: 1100px) {
      .layout { grid-template-columns: minmax(0, 1fr); }
      .panel { position: static; max-height: none; }
      .panel.has-selection { position: sticky; bottom: 0; max-height: 40vh; box-shadow: 0 -6px 18px rgba(23,32,46,.14); }
    }
  </style>
</head>
<body>
  <div class="page">
    <header>
      <h1>Wie die Konzepte zusammenhängen</h1>
      <p>__NODE_COUNT__ Konzepte, __REL_COUNT__ Beziehungen, nach Art getrennt. Ein Klick auf ein Konzept hebt es überall hervor und zeigt alle Begründungen.</p>
    </header>
    <div class="layout">
      <main>
        <section>
          <h2>Was baut worauf auf?</h2>
          <p>Links die Grundlagen. Jeder Pfeil zeigt auf das, was ein Konzept voraussetzt.</p>
          <div class="scroll">__SVG__</div>
          <div class="legend">__LEGEND__</div>
        </section>
        <section>
          <h2>Was muss überall mitgedacht werden?</h2>
          <p>Die Spalten sind Querschnittsanliegen. Ein Punkt heißt: beim Konzept dieser Zeile bewusst berücksichtigen.</p>
          <div class="scroll">__MATRIX__</div>
        </section>
        <div class="two">
          <section class="v">
            <h2>Was verstärkt sich?</h2>
            <p>Das linke Konzept macht das rechte wirksamer.</p>
            __VERSTAERKT__
          </section>
          <section class="s">
            <h2>Wo muss man abwägen?</h2>
            <p>Spannungen, die keine einfache Regel auflöst.</p>
            __SPANNT__
          </section>
        </div>
      </main>
      <aside class="panel" id="panel" aria-live="polite"></aside>
    </div>
  </div>
  <script>
  const DATA = __DATA__;
  const concepts = new Map(DATA.concepts.map(c => [c.id, c]));
  const relations = DATA.relations;
  const state = { node: null, edge: null };
  const panel = document.getElementById('panel');
  const main = document.querySelector('main');

  function make(tag, className, text) {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined) node.textContent = text;
    return node;
  }
  function conceptButton(id) {
    const c = concepts.get(id);
    const button = make('button', 'chip', c.nr + ' ' + c.short);
    button.type = 'button';
    button.style.setProperty('--c', DATA.accents[c.cluster]);
    button.addEventListener('click', () => select(id, null));
    return button;
  }
  function select(node, edge) {
    state.node = node;
    state.edge = edge;
    applyFocus();
    renderPanel();
  }
  function applyFocus() {
    const focus = state.node !== null || state.edge !== null;
    const active = r => state.edge !== null ? r.index === state.edge : r.from === state.node || r.to === state.node;
    const near = new Set(state.node ? [state.node] : []);
    if (focus) relations.filter(active).forEach(r => near.add(r.from).add(r.to));
    main.classList.toggle('has-focus', focus);
    document.getElementById('graph').classList.toggle('has-focus', focus);
    main.querySelectorAll('[data-node]').forEach(el => {
      el.classList.toggle('is-selected', el.dataset.node === state.node);
      el.classList.toggle('is-dim', focus && !near.has(el.dataset.node));
    });
    main.querySelectorAll('[data-edge]').forEach(el => {
      el.classList.toggle('is-active', focus && active(relations[Number(el.dataset.edge)]));
    });
  }
  function relationList(items, id) {
    const list = make('ul', 'rels');
    items.forEach(r => {
      const outgoing = r.from === id;
      const item = make('li');
      item.append(make('span', 'kind ' + r.type, outgoing ? r.label : r.inverse));
      item.append(conceptButton(outgoing ? r.to : r.from));
      item.append(make('p', 'why', r.why));
      list.append(item);
    });
    return list;
  }
  function link(text, href) {
    const a = make('a', '', text);
    a.href = href;
    const p = make('p');
    p.append(a);
    return p;
  }
  function clearButton() {
    const button = make('button', 'clear', 'Auswahl aufheben');
    button.type = 'button';
    button.addEventListener('click', () => select(null, null));
    return button;
  }
  function renderPanel() {
    panel.replaceChildren();
    panel.scrollTop = 0;
    panel.classList.toggle('has-selection', state.node !== null || state.edge !== null);
    if (state.edge !== null) {
      const r = relations[state.edge];
      panel.append(make('h2', '', 'Eine Beziehung'), conceptButton(r.from),
        make('span', 'kind ' + r.type, r.label), conceptButton(r.to),
        make('p', 'why', r.why), clearButton(), link('Zum Register', 'beziehungen.md'));
    } else if (state.node !== null) {
      const c = concepts.get(state.node);
      panel.append(make('h2', '', c.nr + ' ' + c.short), make('p', 'muted', c.title + ' (' + c.clusterLabel + ')'),
        link('Konzeptnotiz öffnen', '../concepts/' + c.file), clearButton());
      [['Von hier aus', r => r.from === c.id], ['Auf dieses Konzept', r => r.to === c.id]].forEach(([title, test]) => {
        const items = relations.filter(test);
        panel.append(make('h3', '', title + ' (' + items.length + ')'));
        panel.append(items.length ? relationList(items, c.id) : make('p', 'muted', 'Keine Beziehung in dieser Richtung.'));
      });
    } else {
      panel.append(make('h2', '', 'Nichts ausgewählt'),
        make('p', 'muted', 'Wähle ein Konzept, einen Pfeil oder einen Punkt, um die Begründung zu lesen.'),
        make('h3', '', 'Am häufigsten verknüpft'));
      DATA.hubs.forEach(hub => {
        const p = make('p');
        p.append(conceptButton(hub.id), make('span', 'muted', hub.degree + ' Beziehungen'));
        panel.append(p);
      });
      panel.append(link('Alle Beziehungen als Tabelle', 'beziehungen.md'));
    }
  }

  main.addEventListener('click', event => {
    const el = event.target.closest('[data-node], [data-edge]');
    if (!el) return;
    if (el.dataset.node) select(el.dataset.node, null);
    else select(null, Number(el.dataset.edge));
  });
  main.querySelectorAll('.node').forEach(node => {
    node.addEventListener('keydown', event => {
      if (event.key === 'Enter' || event.key === ' ') {
        event.preventDefault();
        select(node.dataset.node, null);
      }
    });
  });
  document.addEventListener('keydown', event => { if (event.key === 'Escape') select(null, null); });
  renderPanel();
  </script>
</body>
</html>
"""


def render_relations_html() -> str:
    concepts = _concept_payload()
    relations = _relation_payload()
    degrees = Counter()
    for relation in relations:
        degrees[relation["from"]] += 1
        degrees[relation["to"]] += 1
    hubs = [
        {"id": concept["id"], "degree": degrees.get(concept["id"], 0)}
        for concept in sorted(concepts, key=lambda c: (-degrees.get(c["id"], 0), c["nr"]))[:4]
    ]
    data = {
        "concepts": concepts,
        "relations": relations,
        "accents": {key: style["accent"] for key, style in CLUSTER_STYLE.items()},
        "hubs": hubs,
    }
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    legend = "".join(
        f'<span style="--c:{style["accent"]}">{_esc(style["label"])}</span>'
        for style in CLUSTER_STYLE.values()
    )
    replacements = {
        "__SVG__": render_relations_svg(),
        "__LEGEND__": legend,
        "__MATRIX__": _matrix_html(concepts, relations),
        "__VERSTAERKT__": _pairs_html(concepts, relations, "verstaerkt"),
        "__SPANNT__": _pairs_html(concepts, relations, "spannt"),
        "__NODE_COUNT__": str(len(concepts)),
        "__REL_COUNT__": str(len(relations)),
        "__DATA__": payload,
    }
    page = HTML_TEMPLATE
    for marker, value in replacements.items():
        page = page.replace(marker, value)
    return page


def _cell(value: object) -> str:
    return str(value).replace("|", "\\|").replace("\n", " ")


def _table(shelf: str, notes: list[tuple[Path, dict, str]]) -> list[str]:
    if shelf == "sources":
        lines = ["| Key | Titel | Typ | Datum | Status |", "|---|---|---|---|---|"]
        for path, fm, _ in notes:
            lines.append(
                "| {key} | [{title}]({name}) | {typ} | {date} | {status} |".format(
                    key=_cell(fm.get("key", path.stem)),
                    title=_cell(fm.get("titel", path.stem)),
                    name=path.name,
                    typ=_cell(fm.get("quelle_typ", "")),
                    date=_cell(fm.get("datum", "")),
                    status=_cell(fm.get("status", "")),
                )
            )
        return lines
    if shelf == "claims":
        lines = ["| Claim | Beleglage | Status |", "|---|---|---|"]
        for path, fm, _ in notes:
            lines.append(
                "| [{title}]({name}) | {strength} | {status} |".format(
                    title=_cell(fm.get("titel", path.stem)),
                    name=path.name,
                    strength=_cell(fm.get("beleglage", "")),
                    status=_cell(fm.get("status", "")),
                )
            )
        return lines
    lines = [
        "| Nr | Konzept | Cluster | Reife | Beleglage | Status |",
        "|---|---|---|---|---|---|",
    ]
    for path, fm, _ in notes:
        lines.append(
            "| {nr} | [{title}]({name}) | {cluster} | {maturity} | {strength} | {status} |".format(
                nr=_cell(path.stem.split("_", 1)[0]),
                title=_cell(fm.get("titel", path.stem)),
                name=path.name,
                cluster=_cell(fm.get("cluster", "")),
                maturity=_cell(fm.get("reife", "")),
                strength=_cell(fm.get("beleglage", "")),
                status=_cell(fm.get("status", "")),
            )
        )
    return lines


def render_index(shelf: str) -> str:
    notes = load_notes(shelf)
    lines = [
        "<!-- ERZEUGT von _tools/index.py – nicht von Hand bearbeiten. -->",
        f"# {SHELF_TITLES[shelf]}",
        "",
        f"{len(notes)} Notizen. Neu erzeugen mit `python -I _tools/index.py`.",
        "",
        *_table(shelf, notes),
        "",
    ]
    return "\n".join(lines)


def render_all() -> dict[str, str]:
    files = {f"{shelf}/_index.md": render_index(shelf) for shelf in SHELVES}
    files["_meta/beziehungen.svg"] = render_relations_svg()
    files["_meta/beziehungen.html"] = render_relations_html()
    files["_meta/entscheidungen.md"] = _DECISIONS.render_overview()
    return files


def main() -> int:
    for relative, content in render_all().items():
        target = ROOT / relative
        with target.open("w", encoding="utf-8", newline="\n") as handle:
            handle.write(content)
        print(f"{relative}: geschrieben")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
