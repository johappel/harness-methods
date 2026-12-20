# Schema – Notiztypen, Evidenz und Regeln

## Regalverträge

| Regal | Notiztyp | Aufgabe | Pflichtfelder im Frontmatter |
|---|---|---|---|
| `sources/` | source | Eine Quelle erschließen und begrenzen | `type, key, titel, urheber, datum, quelle, quelle_typ, status, abgerufen, roh` |
| `claims/` | claim | Eine Außenaussage belegen und sicher formulieren | `type, id, titel, status, geprueft, beleglage, quellen` |
| `concepts/` | concept | Eine Idee erklären, anwenden und begrenzen | `type, id, titel, cluster, reife, beleglage, status, aktualisiert, quellen` |

Immer vorhanden: `type` und `titel`. `status` ist `aktuell`/`geprueft` oder
`stub`; `veraltet` löst eine erneute Prüfung aus. `quellen` ist eine Liste von
Source-Keys in eckigen Klammern, z. B. `[dora-2025, spec-kit]`.

## Konzepte

- `cluster`: `richtung`, `arbeitsweise`, `qualitaet` oder `pflege`.
- `reife`: `bewaehrt` (in mehreren unabhängigen Kontexten etabliert),
  `aufkommend` (plausibel und in Praxis verbreitet, aber noch nicht gefestigt)
  oder `umstritten` (Ziel, Nutzen oder Umsetzung werden fachlich debattiert).
- `beleglage`: `stark` (mehrere belastbare, unabhängige Untersuchungen),
  `mittel` (mindestens eine solide Studie/Umfrage oder mehrere unabhängige
  Praxisberichte) oder `begrenzt` (Einzelfall, Anbieterdokumentation, kleine oder
  nicht unabhängige Untersuchung).
- `id` ist der sprechende Slug ohne Nummernpräfix. Dateinamen: `NN_slug.md`.
- Eine Notiz enthält genau eine Kernidee. Aufbau: Kurz gesagt → Worum es geht →
  So setzt man es um → Wo es endet → Belege und Verbindungen.
- Zahlen und Außenaussagen im Konzept sind Kurzverweise: Sie nennen den
  zuständigen Claim und werden dort belegt; keine unverlinkte Eigenbehauptung.

## Quellen

- `quelle_typ`: `forschungsbericht`, `umfrage`, `studie`, `anbieterdokumentation`,
  `erfahrungsbericht` oder `preprint`.
- `roh` zeigt auf einen wörtlichen Auszug unter `sources/raw/`. Der Auszug wird
  nach der Aufnahme nicht mehr verändert: keine Korrekturen, keine Kürzungen
  mitten im Zitat, keine Übersetzung. Ein neuer Abruf ist eine neue Momentaufnahme.
- Die Quellennotiz trennt Inhalt, Kernaussagen und Grenzen. Sie behauptet keine
  Unabhängigkeit, die nicht belegt ist.
- Datumsangaben ohne Tag sind Monatsangaben (`YYYY-MM`).

## Claims

- `beleglage` wie bei Konzepten; `status: geprueft` nur, wenn die zitierte Stelle
  am `geprueft`-Datum mit dem Rohauszug abgeglichen wurde.
- Abschnitte: Behauptung → Beleg (wörtliche Zitate mit Link auf den Rohauszug) →
  Prüfung → Sichere Formulierung → Grenzen.
- Die „sichere Formulierung“ gibt die Aussage zurück, ohne aus Korrelation
  Kausalität, aus einem Einzelfall eine Regel oder aus einem Benchmark eine
  allgemeine Rate zu machen.
- Was nicht belegt ist, wird als Lücke oder offene Frage formuliert, nicht ergänzt.

## Links, Indizes, Status

- Alle internen Links sind relative Markdown-Links und müssen auflösen.
- `_index.md` in jedem Regal sowie `_meta/check.md` werden von Skripten erzeugt.
- **ICM-Linkgraph:** `_meta/graph.jsonl` und `_meta/viz.html` werden mit
  `_tools/links.py` und `_tools/viz.py` aus Markdown-Links und Frontmatter
  erzeugt. Er zeigt, was womit verlinkt ist – nicht, was inhaltlich gilt.
- **Kuratierte Sinnebene:** Typisierte Beziehungen zwischen Konzepten stehen in
  `_meta/beziehungen.md` (Typen, Richtung, Begründung: siehe dort). Diese Ebene
  ist redaktionell und keine automatische Ableitung aus Ordnern oder Links.
  `beziehungen.html` und `beziehungen.svg` werden aus dem Register erzeugt.
  Die „Verwandten Konzepte“ am Notizende sind untypisierte Navigationshilfen
  und ersetzen das Register nicht.
- Gültige IDs: Concept-IDs und Claim-IDs sind kleingeschriebene, bindestrich-
  getrennte ASCII-Slugs; Source-Keys ebenso. Ein Fakt hat einen Ort; andere
  Notizen verlinken ihn, statt ihn zu wiederholen.
- Beim Prüfen gilt: `python -I _tools/check.py`. Ein `fail` stoppt die
  Veröffentlichung, bis die Ursache im Bestand behoben ist.
