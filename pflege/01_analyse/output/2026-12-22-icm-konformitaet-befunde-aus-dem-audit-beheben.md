---
type: pflege-analyse
id: 2026-12-22-icm-konformitaet-befunde-aus-dem-audit-beheben
status: vorschlag
analysiert: 2026-12-22
auftrag: "../../anfragen/2026-12-22-icm-konformitaet-befunde-aus-dem-audit-beheben.md"
---
# Pflegeanalyse: ICM-Konformität – Befunde aus dem Audit beheben

## 1. Einordnung

Änderung an Werkzeugen, Verträgen und Wegweisern. Keine neue Quelle, kein neues
Konzept, keine neue Außenaussage. Befunde 1–3 sind Fehler mit nachvollziehbarer
Ursache:

- Zahlen in `CONTEXT.md` sind von Hand gepflegte Kopien.
- `check_structural_graph` in `_tools/check.py` prüft nur, ob jeder
  Konzeptknoten vorhanden und nicht isoliert ist, nicht ob der Graph aktuell ist.
- `uebersicht.py` liest den Status des verlinkten Pflegefalls nicht.

Befunde 4–7 sind Abweichungen von ICM. Ein Teil lässt sich beheben, der Rest
soll begründet vermerkt werden.

## 2. Strukturelle Nachbarschaft (ICM-Linkgraph)

Betroffen sind Wegweiser und Verträge. An den Konzeptknoten ändert sich nur die
fehlende Indexkante zu Konzept 18 sowie ein neuer Routenlink aus `CONTEXT.md`.
Neue `CONTEXT.md`-Dateien in `_tools/` kommen als Knoten hinzu; `_meta/` und
`_templates/` sind vom Graphen ausgenommen.

`pflege/anfragen/` und `pflege/entscheidungen/` dürfen **keine** eigene
`CONTEXT.md` bekommen: `_tools/entscheidungen.py` liest dort jede `*.md` als
Vorgang, die Prüfung schlüge fehl. Sie werden deshalb in `pflege/CONTEXT.md`
beschrieben.

## 3. Inhaltliche Nachbarschaft (kuratierte Sinnebene)

Keine Zeile in `beziehungen.md` ist betroffen. Konzept 16 (ICM) wird nicht
geändert.

Überschneidung mit dem offenen Fall
[Agenten-Teams und Übergaben](2026-12-21-agenten-teams-und-uebergaben.md): nur
`log.md` (beide hängen an) und erzeugte Dateien.

## 4. Vorgeschlagenes Delta

| Datei | Aktion | Inhalt / Bezug |
|---|---|---|
| `CONTEXT.md` | ändern | Anzahl der Konzepte und Beziehungen streichen (Katalog und Register sind der eine Ort). In Route „Team einführen“ nach dem ICM-Hinweis Konzept 18 ergänzend verlinken. |
| `_tools/check.py` | ändern | Linkgraph mit `links.py` in eine temporäre Datei unter `_meta/` neu erzeugen, mit `_meta/graph.jsonl` vergleichen, Abweichung ist `fail`; temporäre Datei immer löschen. |
| `_pilot/_tools/uebersicht.py` | ändern | Status aus `pflege/entscheidungen/<id>.md` lesen (id = Dateiname der Analyse in `uebernahme`) und anzeigen; fehlt das Blatt: „Status unbekannt“. |
| `_pilot/UEBERSICHT.md` | ändern | Neu erzeugt durch das Skript. |
| `_tools/CONTEXT.md` | neu | Ein Job; je Skript eine Zeile mit Aufruf. |
| `_templates/CONTEXT.md` | neu | Ein Job; je Vorlage eine Zeile mit Zielablage. |
| `_meta/CONTEXT.md` | neu | Ein Job; je Datei: von Hand gepflegt oder erzeugt. |
| `sources/CONTEXT.md` | ändern | Ein Satz zu `raw/` als unveränderlicher Ablage (ersetzt eine eigene Datei dort). |
| `pflege/CONTEXT.md` | ändern | Kurzer Abschnitt: Rolle von `anfragen/`, `entscheidungen/`, warum dort keine `CONTEXT.md` liegt. Abweichung vom Kontextbudget begründet vermerken. Hinweis, dass `blockiert` ein historischer Endzustand ist. |
| `pflege/01_analyse/CONTEXT.md` | ändern | `graph.jsonl` und `beziehungen.md` nicht ganz lesen, sondern nur nach den betroffenen IDs durchsuchen. |
| `pflege/02_anwenden/CONTEXT.md` | ändern | `log.md` nur anhängen, nicht lesen; `beziehungen.md` nur die betroffenen Zeilen. |
| `AGENTS.md` | ändern | Ein Satz: Die Gate-Regeln stehen bewusst im Einstieg, weil sie vor jedem Lesen weiterer Dateien gelten müssen. Höchstens 60 Zeilen. |
| `_pilot/Auftraege/_vorlage/01_verstehen/CONTEXT.md` | ändern | Prüfkriterium aus „Aufgabe“ in einen Abschnitt `## Check` verschieben. |
| `_pilot/Auftraege/_vorlage/02_bearbeiten/CONTEXT.md` | ändern | wie oben |
| `_pilot/Auftraege/_vorlage/03_abschluss/CONTEXT.md` | ändern | wie oben |
| `_meta/graph.jsonl` | ändern | Neu erzeugt. |
| `_meta/viz.html` | ändern | Neu erzeugt. |
| `log.md` | ändern | Eintrag anhängen. |

## 5. Beziehungsdelta

Keines.

## 6. Nicht ändern / offen

- Abgeschlossene Pilotaufträge und Pflegefälle bleiben unverändert.
- `graph.jsonl`, `log.md` und `beziehungen.md` werden nicht aufgeteilt.
- **Kontextbudget:** Auch mit den engeren Leseregeln dürften die Pflege-Stufen
  nach grober Schätzung über 8.000 Tokens bleiben. Das Delta senkt die Last und
  vermerkt den Rest als Abweichung, behebt Befund 4 also nur teilweise.
- **Befund 8** wird nur erklärt, nicht gelöst. Ein Feld wie `erledigt_durch`
  samt Anzeige in der Entscheidungsübersicht änderte den Zustandsautomaten und
  wäre ein eigener Vorgang.
- Vorlagen an drei Orten bleiben: Sie gehören zu verschiedenen Abläufen.

## 7. Aufwand und Risiko

Klein bis mittel. Größtes Risiko ist die neue Graphprüfung: Sie lässt künftig
jeden Lauf scheitern, bei dem der Graph nicht neu gebaut wurde, auch bei reinen
Tippfehlerkorrekturen mit geänderten Links. Das ist beabsichtigt. Erwartete
Probe: Prüfung schlägt vor dem Neubau fehl und besteht danach.

## Übergabe

Der aktuelle Entscheidungsstand dieses Vorschlags steht im Entscheidungsblatt
`../../entscheidungen/2026-12-22-icm-konformitaet-befunde-aus-dem-audit-beheben.md`.
Die Analyse ist die angebotene Fassung; ihre Freigabe wird nicht in diesem
Dokument eingetragen.
