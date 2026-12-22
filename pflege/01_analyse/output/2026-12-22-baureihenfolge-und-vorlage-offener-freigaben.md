---
type: pflege-analyse
id: 2026-12-22-baureihenfolge-und-vorlage-offener-freigaben
status: vorschlag
analysiert: 2026-12-22
auftrag: "../../anfragen/2026-12-22-baureihenfolge-und-vorlage-offener-freigaben.md"
---
# Pflegeanalyse: Baureihenfolge und Vorlage offener Freigaben

## 1. Einordnung

Änderung an Verträgen und Einstieg. `index.py` erzeugt die Kataloge, deren Links
in den Linkgraphen eingehen; er muss deshalb zuerst laufen. Die Regalverträge
bauen den Graphen gar nicht und scheitern an der Prüfung ebenso, wenn sich Links
ändern.

## 2. Strukturelle Nachbarschaft (ICM-Linkgraph)

Nur Verträge und Wegweiser; keine Konzeptknoten betroffen.

## 3. Inhaltliche Nachbarschaft (kuratierte Sinnebene)

Keine Zeile in `beziehungen.md` betroffen.

## 4. Vorgeschlagenes Delta

| Datei | Aktion | Inhalt / Bezug |
|---|---|---|
| `pflege/02_anwenden/CONTEXT.md` | ändern | Befehlsfolge: `index.py`, `links.py`, `viz.py`, `entscheidungen.py pruefen`, `check.py`. |
| `CONTEXT.md` | ändern | Unter „Prüfung und Pflege“ dieselbe Reihenfolge nennen. Veralteten Verweis auf `## Freigabe` durch „Freigabe im Entscheidungsblatt“ ersetzen. |
| `concepts/CONTEXT.md` | ändern | Nach `index.py` den Linkgraphen neu bauen (Verweis auf „Prüfung und Pflege“). |
| `claims/CONTEXT.md` | ändern | wie oben |
| `sources/CONTEXT.md` | ändern | wie oben |
| `AGENTS.md` | ändern | Gate-Regel: Offene Freigaben in jedem Chat vorlegen, auch mit anderem Auftrag, spätestens am Ende der Antwort, mit Links, Revision, Kurzfassung und A/B/C. Eine Erwähnung genügt nicht. Vorher prüfen, ob der Vorschlag noch zum Bestand passt; sonst darauf hinweisen. Höchstens 60 Zeilen. |
| `pflege/CONTEXT.md` | ändern | Im Entscheidungsdialog dieselbe Regel statt „ohne konkreten Arbeitsauftrag“. |
| `_meta/graph.jsonl` | ändern | Neu erzeugt. |
| `_meta/viz.html` | ändern | Neu erzeugt. |
| `log.md` | ändern | Eintrag anhängen. |

## 5. Beziehungsdelta

Keines.

## 6. Nicht ändern / offen

- Werkzeuge bleiben unverändert.
- Die Vorlage bleibt eine Regel im Text; kein Skript erzwingt sie.

## 7. Aufwand und Risiko

Klein. Risiko: Die Regel unterbricht auch kurze Fragen mit einer Vorlage. Das
entspricht der Rückmeldung.

## Übergabe

Der Entscheidungsstand steht im Entscheidungsblatt
`../../entscheidungen/2026-12-22-baureihenfolge-und-vorlage-offener-freigaben.md`.
