#!/usr/bin/env python3
"""Erzeugt Kataloge und Beziehungsvisualisierung. Nur Standardbibliothek."""

from __future__ import annotations

import html
import importlib.util
import json
import math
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
CLUSTER_BOXES = {
    "richtung": {"x": 24, "y": 96, "w": 440, "h": 368},
    "arbeitsweise": {"x": 484, "y": 96, "w": 836, "h": 368},
    "qualitaet": {"x": 24, "y": 478, "w": 756, "h": 436},
    "pflege": {"x": 800, "y": 478, "w": 520, "h": 436},
}
NODE_CENTERS = {
    "produktabsicht": (130, 220),
    "spec-first": (350, 220),
    "kontext-kuratierung": (240, 380),
    "repo-als-gedaechtnis": (590, 220),
    "kleine-batches": (805, 220),
    "architektur-invarianten": (1020, 220),
    "autonomiestufen": (1210, 380),
    "sicherheit-als-pflichtpruefung": (130, 600),
    "ausfuehrbare-pruefungen": (360, 600),
    "deterministische-leitplanken": (630, 600),
    "menschliche-verantwortung": (360, 815),
    "pflege-durch-reparatur": (920, 625),
    "wirkung-statt-output": (1140, 800),
    "graph-orchestrierung": (805, 380),
    "agenten-schwaerme": (590, 380),
    "interpretable-context-methodology": (1020, 300),
    "llm-wiki": (1000, 430),
    "skills-as-folders": (1225, 230),
    "agenten-teams": (590, 300),
}
CARD_W, CARD_H = 192, 58
CANVAS_W, CANVAS_H = 1344, 946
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
        result.append(
            {
                "id": cid,
                "nr": path.stem.split("_", 1)[0],
                "title": str(fm.get("titel", cid)),
                "short": " ".join(label_lines),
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
                "color": info["color"],
                "why": relation["warum"],
            }
        )
    return result


def _esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def _boundary_point(source: tuple[float, float], target: tuple[float, float]) -> tuple[float, float]:
    dx, dy = target[0] - source[0], target[1] - source[1]
    if abs(dx) < 1e-9 and abs(dy) < 1e-9:
        return source
    limits = []
    if abs(dx) > 1e-9:
        limits.append((CARD_W / 2 + 4) / abs(dx))
    if abs(dy) > 1e-9:
        limits.append((CARD_H / 2 + 4) / abs(dy))
    scale = min(limits)
    return source[0] + dx * scale, source[1] + dy * scale


def _svg_style() -> str:
    return """<style>
    #graph { font-family: "Segoe UI", system-ui, -apple-system, sans-serif; }
    .cluster-bg { stroke-width: 1.3; }
    .cluster-label { font-size: 16px; font-weight: 700; letter-spacing: .02em; pointer-events: none; }
    .svg-caption { font-size: 13px; font-weight: 600; fill: #364152; letter-spacing: .01em; }
    .svg-legend { font-size: 12px; fill: #536273; }
    .node { cursor: pointer; outline: none; transition: opacity .12s ease; }
    .node-card { fill: #ffffff; stroke: #cbd5e1; stroke-width: 1.4; transition: stroke .12s ease, stroke-width .12s ease; }
    .node:hover .node-card, .node:focus .node-card { stroke: #0f172a; stroke-width: 2; }
    .node.is-selected .node-card { stroke: #0f172a; stroke-width: 2.5; }
    .node.is-dim { opacity: .28; }
    .node-nr { font-size: 12.5px; font-weight: 700; fill: #ffffff; }
    .node-label { font-size: 13.2px; font-weight: 600; fill: #1e293b; }
    .edge { fill: none; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; opacity: .34; transition: opacity .12s ease, stroke-width .12s ease; }
    .edge.type-baut_auf { stroke: #2563eb; }
    .edge.type-bedacht_in { stroke: #0d9488; stroke-dasharray: 2 7; }
    .edge.type-verstaerkt { stroke: #65a30d; stroke-dasharray: 10 5; }
    .edge.type-spannt { stroke: #d97706; stroke-dasharray: 5 6; }
    .edge-hit { fill: none; stroke: transparent; stroke-width: 15; pointer-events: stroke; cursor: pointer; }
    .edge-group:hover .edge { opacity: .95; stroke-width: 2.8; }
    #graph.has-focus .edge { opacity: .07; }
    #graph.has-focus .edge.is-active { opacity: 1; stroke-width: 3.2; }
    #graph.has-focus .node:not(.is-selected):not(.is-neighbor) { opacity: .28; }
    </style>"""


def render_relations_svg() -> str:
    """Erzeugt die statische SVG-Grafik aus dem typisierten Register."""
    concepts = _concept_payload()
    relations = load_relations()
    by_id = {concept["id"]: concept for concept in concepts}
    pair_groups: dict[tuple[str, str], list[int]] = {}
    for index, relation in enumerate(relations):
        key = tuple(sorted((relation["von"], relation["nach"])))
        pair_groups.setdefault(key, []).append(index)
    parts = [
        f'<svg id="graph" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CANVAS_W} {CANVAS_H}" '
        'role="img" aria-labelledby="graph-title graph-desc">',
        f'<title id="graph-title">Inhaltliche Beziehungen zwischen {len(concepts)} Konzepten</title>',
        f'<desc id="graph-desc">{len(concepts)} Konzeptknoten in vier Clustern, verbunden durch {len(relations)} typisierte Beziehungen.</desc>',
        _svg_style(),
        "<defs>",
        '<filter id="card-shadow" x="-20%" y="-30%" width="140%" height="160%">'
        '<feDropShadow dx="0" dy="2" stdDeviation="2.3" flood-color="#0f172a" flood-opacity="0.10"/>'
        "</filter>",
    ]
    for typ in RELATION_ORDER:
        info = RELATION_TYPES[typ]
        if not info["arrow"]:
            continue
        parts.append(
            f'<marker id="arrow-{typ}" viewBox="0 0 10 10" refX="9" refY="5" '
            f'markerUnits="userSpaceOnUse" markerWidth="12" markerHeight="12" orient="auto-start-reverse">'
            f'<path d="M 0 0 L 10 5 L 0 10 z" fill="{info["color"]}"/></marker>'
        )
    parts.append("</defs>")
    parts.append(
        f'<text class="svg-caption" x="24" y="49">{len(concepts)} Konzepte · {len(relations)} typisierte Beziehungen</text>'
    )
    legend_x = 752.0
    for typ in RELATION_ORDER:
        info = RELATION_TYPES[typ]
        dash = f' stroke-dasharray="{info["dash"]}"' if info["dash"] else ""
        parts.append(
            f'<line x1="{legend_x:.0f}" y1="44" x2="{legend_x + 26:.0f}" y2="44" '
            f'stroke="{info["color"]}" stroke-width="2.2"{dash}/>'
        )
        parts.append(
            f'<text class="svg-legend" x="{legend_x + 33:.0f}" y="48">{_esc(info["short"])}</text>'
        )
        legend_x += 45 + len(info["short"]) * 6.6 + 16

    for cluster, box in CLUSTER_BOXES.items():
        style = CLUSTER_STYLE[cluster]
        parts.append(
            f'<rect class="cluster-bg" data-cluster="{cluster}" x="{box["x"]}" y="{box["y"]}" '
            f'width="{box["w"]}" height="{box["h"]}" rx="22" fill="{style["fill"]}" stroke="{style["stroke"]}"/>'
        )
        parts.append(
            f'<text class="cluster-label" x="{box["x"] + 20}" y="{box["y"] + 31}" '
            f'fill="{style["accent"]}">{_esc(style["label"])}</text>'
        )

    parts.append('<g class="edges">')
    for index, relation in enumerate(relations):
        source_id, target_id, typ = relation["von"], relation["nach"], relation["typ"]
        source, target = NODE_CENTERS[source_id], NODE_CENTERS[target_id]
        key = tuple(sorted((source_id, target_id)))
        group = pair_groups[key]
        position = group.index(index)
        if len(group) == 1:
            bend = 16.0 if source_id < target_id else -16.0
        else:
            bend = (position - (len(group) - 1) / 2) * 34.0
        start = _boundary_point(source, target)
        end = _boundary_point(target, source)
        mid_x, mid_y = (start[0] + end[0]) / 2, (start[1] + end[1]) / 2
        dx, dy = end[0] - start[0], end[1] - start[1]
        length = math.hypot(dx, dy) or 1.0
        ctrl_x = mid_x - dy / length * bend
        ctrl_y = mid_y + dx / length * bend
        path = (
            f"M {start[0]:.1f},{start[1]:.1f} "
            f"Q {ctrl_x:.1f},{ctrl_y:.1f} {end[0]:.1f},{end[1]:.1f}"
        )
        info = RELATION_TYPES[typ]
        marker = f' marker-end="url(#arrow-{typ})"' if info["arrow"] else ""
        source_title = by_id.get(source_id, {}).get("short", source_id)
        target_title = by_id.get(target_id, {}).get("short", target_id)
        title = f"{source_title} {info['label']} {target_title} – {relation['warum']}"
        parts.append(
            f'<g class="edge-group" data-edge="{index}" data-from="{source_id}" data-to="{target_id}" data-type="{typ}">'
            f'<path class="edge type-{typ}" d="{path}"{marker}/>'
            f'<path class="edge-hit" d="{path}"/>'
            f"<title>{_esc(title)}</title></g>"
        )
    parts.append("</g>")

    parts.append('<g class="nodes">')
    for concept in concepts:
        cid = concept["id"]
        cx, cy = NODE_CENTERS.get(cid, (0, 0))
        style = CLUSTER_STYLE.get(concept["cluster"], CLUSTER_STYLE["qualitaet"])
        lines = concept["labelLines"]
        if len(lines) == 1:
            label = f'<text class="node-label" x="-42" y="4.5">{_esc(lines[0])}</text>'
        else:
            label = (
                f'<text class="node-label" x="-42" y="-3">'
                f'<tspan x="-42" dy="0">{_esc(lines[0])}</tspan>'
                f'<tspan x="-42" dy="16">{_esc(lines[1])}</tspan></text>'
            )
        parts.append(
            f'<g class="node" data-node="{cid}" transform="translate({cx},{cy})" tabindex="0" role="button" '
            f'aria-label="{_esc(concept["nr"] + " " + concept["short"] + ", Cluster " + concept["clusterLabel"])}">'
            f"<title>{_esc(concept['title'])}</title>"
            f'<rect class="node-card" x="{-CARD_W // 2}" y="{-CARD_H // 2}" width="{CARD_W}" height="{CARD_H}" '
            f'rx="14" filter="url(#card-shadow)"/>'
            f'<circle cx="-68" cy="0" r="18" fill="{style["accent"]}"/>'
            f'<text class="node-nr" x="-68" y="4" text-anchor="middle">{_esc(concept["nr"])}</text>'
            f"{label}</g>"
        )
    parts.append("</g>")
    parts.append("</svg>")
    return "\n".join(parts)


def _filters_html(relation_count: int) -> str:
    counts = Counter(relation["typ"] for relation in load_relations())
    buttons = [
        f'<button class="filter-btn" type="button" data-type="all" aria-pressed="true" '
        f'style="--c:#64748b"><span>Alle</span><span class="filter-count">{relation_count}</span></button>'
    ]
    for typ in RELATION_ORDER:
        info = RELATION_TYPES[typ]
        buttons.append(
            f'<button class="filter-btn" type="button" data-type="{typ}" aria-pressed="true" '
            f'style="--c:{info["color"]}"><span class="swatch swatch-{typ}"></span>'
            f'<span>{_esc(info["short"])}</span><span class="filter-count">{counts.get(typ, 0)}</span></button>'
        )
    return "\n".join(buttons)


HTML_TEMPLATE = """<!doctype html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Inhaltliche Beziehungen – KI-gestützte Softwareentwicklung</title>
  <style>
    :root {
      --bg: #f5f3ee; --paper: #ffffff; --ink: #18212f; --muted: #596879;
      --line: #d9dee7; --shadow: 0 12px 34px rgba(24,33,47,.075);
      --blue: #2563eb; --teal: #0d9488; --green: #65a30d; --orange: #d97706;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0; color: var(--ink); background: linear-gradient(180deg, #f8f6f1 0%, #eef2f5 100%);
      font-family: "Segoe UI", system-ui, -apple-system, sans-serif; line-height: 1.5;
    }
    .page { max-width: 1560px; margin: 0 auto; padding: 28px 24px 32px; }
    header { margin-bottom: 18px; }
    .kicker { font-size: 11px; letter-spacing: .15em; text-transform: uppercase; color: #8a5a18; font-weight: 700; margin-bottom: 7px; }
    h1 { font-size: clamp(30px, 4vw, 43px); margin: 0 0 8px; letter-spacing: -.03em; line-height: 1.08; }
    .lead { color: #52606f; max-width: 950px; margin: 0; font-size: 15px; }
    .layout { display: grid; grid-template-columns: minmax(0, 1fr) 390px; gap: 18px; align-items: start; }
    .canvas-card, .panel { background: var(--paper); border: 1px solid var(--line); border-radius: 20px; box-shadow: var(--shadow); }
    .canvas-card { padding: 14px 14px 10px; min-width: 0; }
    .toolbar { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; justify-content: space-between; padding: 3px 5px 11px; }
    .filters { display: flex; flex-wrap: wrap; gap: 6px; }
    .filter-btn {
      display: inline-flex; align-items: center; gap: 7px; border: 1px solid #cbd5e1; background: #fff;
      color: #334155; border-radius: 999px; padding: 6px 11px; font: 600 12.5px/1.2 "Segoe UI", system-ui, sans-serif;
      cursor: pointer; transition: background .12s, opacity .12s, border-color .12s;
    }
    .filter-btn:hover { border-color: #64748b; }
    .filter-btn[aria-pressed="true"] { background: #f1f5f9; border-color: #94a3b8; color: #0f172a; }
    .filter-btn[aria-pressed="false"] { opacity: .42; text-decoration: line-through; background: #fff; }
    .filter-btn .swatch { display: inline-block; width: 18px; height: 0; border-top: 2.5px solid var(--c); }
    .filter-btn .swatch-bedacht_in { border-top-style: dotted; }
    .filter-btn .swatch-verstaerkt, .filter-btn .swatch-spannt { border-top-style: dashed; }
    .filter-count { color: #64748b; font-weight: 600; font-size: 11.5px; background: #f1f5f9; border-radius: 999px; padding: 1px 6px; }
    .filter-btn[aria-pressed="false"] .filter-count { background: transparent; }
    .reset-btn {
      border: 0; background: transparent; color: #64748b; cursor: pointer; font: 600 12.5px "Segoe UI", system-ui, sans-serif;
      padding: 6px 4px; text-decoration: underline; text-decoration-color: #cbd5e1; text-underline-offset: 3px;
    }
    .reset-btn:hover { color: #0f172a; }
    .graph-wrap { border-radius: 14px; overflow: hidden; background: #fbfcfe; border: 1px solid #e8edf4; }
    .graph-wrap svg { display: block; width: 100%; height: auto; }
    .hint { color: #66768a; font-size: 12.5px; margin: 10px 5px 2px; }
    .panel { padding: 22px 22px 24px; min-height: 674px; position: sticky; top: 18px; }
    .eyebrow { font-size: 11px; letter-spacing: .13em; text-transform: uppercase; color: #7b8797; font-weight: 700; margin-bottom: 6px; }
    .panel h2 { font-size: 23px; margin: 0 0 8px; letter-spacing: -.025em; line-height: 1.18; }
    .panel h3 { font-size: 11.5px; text-transform: uppercase; letter-spacing: .11em; color: #6b7a8c; margin: 24px 0 8px; }
    .panel p { margin: 0 0 10px; }
    .panel .muted { color: #607085; font-size: 13px; }
    .open-link { display: inline-block; font-size: 13px; font-weight: 700; color: #8a4b08; text-decoration: none; margin: 4px 0 2px; }
    .open-link:hover { text-decoration: underline; }
    .clear-focus { display: block; border: 0; padding: 0; background: transparent; color: #64748b; font: 500 12.5px "Segoe UI", system-ui, sans-serif; cursor: pointer; text-decoration: underline; text-underline-offset: 3px; margin: 6px 0 0; }
    .clear-focus:hover { color: #0f172a; }
    .rel-list { list-style: none; padding: 0; margin: 0; display: grid; gap: 9px; }
    .rel-item { border-left: 3px solid var(--c); background: #f8fafc; border-radius: 0 11px 11px 0; padding: 10px 11px 10px 12px; }
    .rel-item.rel-baut_auf { --c: #2563eb; }
    .rel-item.rel-bedacht_in { --c: #0d9488; }
    .rel-item.rel-verstaerkt { --c: #65a30d; }
    .rel-item.rel-spannt { --c: #d97706; }
    .rel-head { display: flex; flex-wrap: wrap; align-items: center; gap: 6px 8px; margin-bottom: 5px; }
    .type-pill { font-size: 10.5px; font-weight: 700; letter-spacing: .02em; border-radius: 999px; padding: 3px 8px; white-space: nowrap; }
    .pill-baut_auf { color: #1d4ed8; background: #eaf2ff; }
    .pill-bedacht_in { color: #0f766e; background: #e3f7f3; }
    .pill-verstaerkt { color: #4d7c0f; background: #eef8dc; }
    .pill-spannt { color: #b45309; background: #fff2dc; }
    .rel-target { border: 0; padding: 0; background: transparent; color: #1e293b; font: 700 13.5px/1.3 "Segoe UI", system-ui, sans-serif; cursor: pointer; text-align: left; text-decoration: underline; text-decoration-color: #cbd5e1; text-underline-offset: 3px; }
    .rel-target:hover { color: #0f172a; text-decoration-color: #0f172a; }
    .why { color: #526273; font-size: 12.8px; line-height: 1.48; margin: 0; }
    .empty-state .lead { color: #526273; font-size: 14px; max-width: none; }
    .stats { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin: 18px 0 6px; }
    .stat { background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 12px; padding: 11px 10px; }
    .stat strong { display: block; font-size: 23px; line-height: 1.1; letter-spacing: -.03em; }
    .stat span { display: block; color: #69788a; font-size: 11px; line-height: 1.25; margin-top: 4px; }
    .tips { margin: 10px 0 0; padding-left: 18px; color: #526273; font-size: 13px; }
    .tips li { margin-bottom: 6px; }
    .endpoint { font-size: 15px; margin: 0 0 5px; }
    .edge-statement { display: flex; flex-wrap: wrap; align-items: center; gap: 7px; margin: 9px 0 12px; }
    .edge-symbol { font-size: 17px; font-weight: 700; color: #64748b; }
    .legend-foot { color: #7b8797; font-size: 12px; margin-top: 18px; padding-top: 12px; border-top: 1px solid #e8edf4; }
    .legend-foot code { font: 12px Consolas, monospace; color: #526273; }
    @media (max-width: 1100px) {
      .layout { grid-template-columns: 1fr; }
      .panel { position: static; min-height: 0; }
      .empty-state .stats { max-width: 520px; }
    }
    @media (prefers-reduced-motion: reduce) { * { transition: none !important; } }
  </style>
</head>
<body>
  <div class="page">
    <header>
      <div class="kicker">ICM-Wissensbundle · Beziehungsregister</div>
      <h1>Konzepte hängen zusammen – aber nicht alle gleich.</h1>
      <p class="lead">__NODE_COUNT__ Konzepte, __REL_COUNT__ typisierte Beziehungen: Manche Konzepte bauen auf anderen auf, manche sind Querschnittsanliegen, die in vielen anderen bedacht werden müssen. Wieder andere verstärken sich gegenseitig oder stehen in Spannung. Die Pfeile zeigen die Richtung der Aussage; ein Klick auf Knoten oder Kante erklärt sie.</p>
    </header>
    <div class="layout">
      <main class="canvas-card">
        <div class="toolbar">
          <div class="filters" role="group" aria-label="Beziehungstypen filtern">
            __FILTERS__
          </div>
          <button class="reset-btn" id="reset" type="button">Alles zurücksetzen</button>
        </div>
        <div class="graph-wrap">
          __SVG__
        </div>
        <p class="hint">Knoten anklicken: ein- und ausgehende Beziehungen mit Begründung. Kante anklicken: einzelne Beziehung. Typen oben ein-/ausblenden.</p>
      </main>
      <aside class="panel" id="panel" aria-live="polite"></aside>
    </div>
  </div>
  <script>
  const DATA = __DATA__;
  const REL = DATA.relationTypes;
  const concepts = new Map(DATA.concepts.map(c => [c.id, c]));
  const relations = DATA.relations;
  const ALL_TYPES = Object.keys(REL);
  const state = { node: null, edge: null, types: new Set(ALL_TYPES) };
  const svg = document.getElementById('graph');
  const panel = document.getElementById('panel');

  function make(tag, className, text) {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined) node.textContent = text;
    return node;
  }
  function conceptButton(id) {
    const c = concepts.get(id);
    const button = make('button', 'rel-target', c.nr + ' ' + c.short);
    button.type = 'button';
    button.dataset.node = id;
    button.addEventListener('click', () => selectNode(id));
    return button;
  }
  function clearSelection() {
    state.node = null;
    state.edge = null;
    applyFocus();
    renderPanel();
  }
  function selectNode(id) {
    state.node = id;
    state.edge = null;
    applyFocus();
    renderPanel();
  }
  function selectEdge(index) {
    state.edge = index;
    state.node = null;
    applyFocus();
    renderPanel();
  }
  function applyFocus() {
    const hasFocus = state.node !== null || state.edge !== null;
    svg.classList.toggle('has-focus', hasFocus);
    const activeNodes = new Set();
    document.querySelectorAll('.edge-group').forEach(group => {
      const index = Number(group.dataset.edge);
      const edge = relations[index];
      const allowed = state.types.has(edge.type);
      group.style.display = allowed ? '' : 'none';
      let related = false;
      if (allowed) {
        if (state.edge !== null) related = index === state.edge;
        else if (state.node !== null) related = edge.from === state.node || edge.to === state.node;
      }
      group.classList.toggle('is-active', related);
      if (related) {
        activeNodes.add(edge.from);
        activeNodes.add(edge.to);
      }
    });
    if (hasFocus && state.node !== null) activeNodes.add(state.node);
    document.querySelectorAll('.node').forEach(node => {
      const id = node.dataset.node;
      node.classList.toggle('is-selected', state.node === id);
      node.classList.toggle('is-neighbor', activeNodes.has(id));
      node.classList.toggle('is-dim', hasFocus && !activeNodes.has(id));
    });
  }
  function syncFilters() {
    document.querySelectorAll('.filter-btn').forEach(button => {
      const type = button.dataset.type;
      const on = type === 'all' ? state.types.size === ALL_TYPES.length : state.types.has(type);
      button.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
  }
  function addRelationList(title, items, outgoing) {
    panel.append(make('h3', '', title + ' (' + items.length + ')'));
    if (!items.length) {
      panel.append(make('p', 'muted', 'Keine Beziehung dieses Typs.'));
      return;
    }
    const list = make('ul', 'rel-list');
    items.forEach(edge => {
      const item = make('li', 'rel-item rel-' + edge.type);
      const head = make('div', 'rel-head');
      head.append(make('span', 'type-pill pill-' + edge.type, outgoing ? edge.label : edge.inverse));
      head.append(conceptButton(outgoing ? edge.to : edge.from));
      item.append(head);
      item.append(make('p', 'why', edge.why));
      list.append(item);
    });
    panel.append(list);
  }
  function renderEmptyPanel() {
    const box = make('div', 'empty-state');
    box.append(make('div', 'eyebrow', 'Orientierung'));
    box.append(make('h2', '', 'Konzept oder Kante wählen'));
    box.append(make('p', 'lead', 'Die Grafik zeigt nicht nur „siehe auch“, sondern die Art der inhaltlichen Abhängigkeit. Wähle einen Knoten für alle ein- und ausgehenden Beziehungen oder eine Kante für eine einzelne Begründung.'));
    const stats = make('div', 'stats');
    [['Konzepte', DATA.stats.concepts], ['Beziehungen', DATA.stats.relations], ['Typen', DATA.stats.types]].forEach(pair => {
      const item = make('div', 'stat');
      item.append(make('strong', '', pair[1]));
      item.append(make('span', '', pair[0]));
      stats.append(item);
    });
    box.append(stats);
    const tips = make('ul', 'tips');
    DATA.hubs.forEach(hub => {
      const c = concepts.get(hub.id);
      const li = make('li');
      li.append(document.createTextNode('Am häufigsten verknüpft: '));
      li.append(conceptButton(hub.id));
      li.append(document.createTextNode(' (' + hub.degree + ')'));
      tips.append(li);
    });
    box.append(tips);
    const foot = make('p', 'legend-foot');
    foot.append(document.createTextNode('Register: '));
    const link = make('a', 'open-link', 'alle Beziehungen als Tabelle');
    link.href = 'beziehungen.md';
    foot.append(link);
    box.append(foot);
    panel.replaceChildren(box);
  }
  function renderNodePanel(c) {
    panel.replaceChildren();
    panel.append(make('div', 'eyebrow', 'Konzept · ' + c.clusterLabel));
    panel.append(make('h2', '', c.nr + ' ' + c.short));
    const meta = make('p', 'muted', c.clusterLabel + ' · ' + c.title);
    panel.append(meta);
    const link = make('a', 'open-link', 'Konzeptnotiz öffnen ↗');
    link.href = '../concepts/' + c.file;
    panel.append(link);
    const clear = make('button', 'clear-focus', 'Fokus aufheben');
    clear.type = 'button';
    clear.addEventListener('click', clearSelection);
    panel.append(clear);
    const outgoing = relations.filter(edge => edge.from === c.id);
    const incoming = relations.filter(edge => edge.to === c.id);
    addRelationList('Ausgehend', outgoing, true);
    addRelationList('Eingehend', incoming, false);
  }
  function renderEdgePanel(edge) {
    panel.replaceChildren();
    panel.append(make('div', 'eyebrow', 'Beziehung · ' + edge.typeLabel));
    panel.append(make('h2', '', edge.typeLabel));
    const from = concepts.get(edge.from);
    const to = concepts.get(edge.to);
    const fr = make('p', 'endpoint');
    fr.append(conceptButton(from.id));
    const statement = make('div', 'edge-statement');
    statement.append(make('span', 'edge-symbol', edge.type === 'spannt' ? '↔' : '→'));
    statement.append(make('span', 'type-pill pill-' + edge.type, edge.label));
    statement.append(conceptButton(to.id));
    const clear = make('button', 'clear-focus', 'Fokus aufheben');
    clear.type = 'button';
    clear.addEventListener('click', clearSelection);
    panel.append(fr, statement, make('p', 'why', edge.why));
    panel.append(clear);
    const links = make('p', 'muted');
    links.style.marginTop = '14px';
    links.append(document.createTextNode('Im Register: '));
    const link = make('a', 'open-link', 'beziehungen.md');
    link.href = 'beziehungen.md';
    links.append(link);
    panel.append(links);
  }
  function renderPanel() {
    if (state.edge !== null) {
      renderEdgePanel(relations[state.edge]);
    } else if (state.node !== null) {
      renderNodePanel(concepts.get(state.node));
    } else {
      renderEmptyPanel();
    }
  }

  document.querySelectorAll('.node').forEach(node => {
    const id = node.dataset.node;
    node.addEventListener('click', event => {
      event.stopPropagation();
      selectNode(id);
    });
    node.addEventListener('keydown', event => {
      if (event.key === 'Enter' || event.key === ' ') {
        event.preventDefault();
        selectNode(id);
      }
    });
  });
  document.querySelectorAll('.edge-group').forEach(group => {
    const index = Number(group.dataset.edge);
    group.addEventListener('click', event => {
      event.stopPropagation();
      selectEdge(index);
    });
  });
  svg.addEventListener('click', event => {
    if (event.target === svg || event.target.classList.contains('cluster-bg')) clearSelection();
  });
  document.querySelectorAll('.filter-btn').forEach(button => {
    button.addEventListener('click', () => {
      const type = button.dataset.type;
      if (type === 'all') {
        state.types = new Set(ALL_TYPES);
      } else {
        if (state.types.has(type)) state.types.delete(type);
        else state.types.add(type);
        if (!state.types.size) state.types.add(type);
      }
      syncFilters();
      applyFocus();
    });
  });
  document.getElementById('reset').addEventListener('click', () => {
    state.node = null;
    state.edge = null;
    state.types = new Set(ALL_TYPES);
    syncFilters();
    applyFocus();
    renderPanel();
  });
  syncFilters();
  applyFocus();
  renderPanel();
  </script>
</body>
</html>
"""


def render_relations_html() -> str:
    concepts = _concept_payload()
    relations = _relation_payload()
    counts = Counter(relation["type"] for relation in relations)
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
        "relationTypes": RELATION_TYPES,
        "stats": {"concepts": len(concepts), "relations": len(relations), "types": len(RELATION_ORDER)},
        "hubs": hubs,
    }
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    svg = render_relations_svg()
    page = HTML_TEMPLATE.replace("__SVG__", svg)
    page = page.replace("__FILTERS__", _filters_html(len(relations)))
    page = page.replace("__DATA__", payload)
    page = page.replace("__NODE_COUNT__", str(len(concepts)))
    page = page.replace("__REL_COUNT__", str(len(relations)))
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
