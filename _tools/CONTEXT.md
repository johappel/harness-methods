# _tools – Skripte des Bundles

Ein Job: mechanisch bauen und prüfen. Nur Standardbibliothek, Aufruf aus dem
Wurzelverzeichnis mit `python -I`.

| Skript | Aufgabe |
|---|---|
| `check.py` | vollständige Prüfung, schreibt `_meta/check.md` |
| `entscheidungen.py` | Zustand der Pflegefälle führen und prüfen |
| `index.py` | Kataloge, Sinngraph und Entscheidungsübersicht erzeugen |
| `links.py` | Links und Eingaben prüfen, mit `--graph` den Linkgraphen schreiben |
| `pages.py` | Beziehungsseite für GitHub Pages bauen (`.github/workflows/pages.yml`) |
| `new_pflegefall.py` | Pflegefall aus der Vorlage anlegen |
| `viz.py` | Linkgraph als `_meta/viz.html` zeichnen |

Die genauen Aufrufe stehen unter [Prüfung und Pflege](../CONTEXT.md#prüfung-und-pflege).
