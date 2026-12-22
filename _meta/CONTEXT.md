# _meta – Regeln und erzeugte Ansichten

Ein Job: festhalten, wie der Bestand aufgebaut ist und in welchem Zustand er ist.

| Datei | Herkunft |
|---|---|
| `schema.md` | von Hand: Felder, Status, Regeln |
| `beziehungen.md` | von Hand über die Pflege-Pipeline: typisierte Beziehungen |
| `check.md` | erzeugt von `_tools/check.py` |
| `entscheidungen.md` | erzeugt von `_tools/entscheidungen.py` |
| `graph.jsonl` | erzeugt von `_tools/links.py` |
| `viz.html` | erzeugt von `_tools/viz.py` |
| `beziehungen.html`, `beziehungen.svg` | erzeugt von `_tools/index.py` |
| `*-vorschau.png` | Vorschaubilder |

Erzeugte Dateien werden nie von Hand bearbeitet.
