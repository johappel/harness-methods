# KI-gestützte Softwareentwicklung – Einstieg

Dieser Workspace ist ein ICM-Knowledge-Bundle über Konzepte, mit denen Software
mit KI verantwortbar neu gebaut und gepflegt werden kann. Er enthält Wissen und
Belege, kein fertiges Produkt und keine Werkzeugpflicht.

## Wo bin ich?

Im Wurzelverzeichnis. Die Landkarte des Wissens steht in [CONTEXT.md](CONTEXT.md).
Der Aufbau folgt Interpretable Context Methodology (ICM): kleine Wegweiser,
getrennte Regale, prüfbare Notizen, ein Gedanke pro Konzept.

## Wohin?

| Aufgabe | Zuerst lesen | Dann |
|---|---|---|
| Thema verstehen | [CONTEXT.md](CONTEXT.md) | eine passende Route wählen |
| Software neu bauen | [01 Produktabsicht](concepts/01_produktabsicht.md) | [Route „Neu bauen“](CONTEXT.md#route-neu-bauen) |
| Software pflegen | [12 Pflege](concepts/12_pflege-durch-reparatur.md) | [Route „Pflegen“](CONTEXT.md#route-pflegen) |
| Team einführen | [13 Wirkung](concepts/13_wirkung-statt-output.md) | [Route „Team einführen“](CONTEXT.md#route-team-einführen) |
| Risiken prüfen | [09 Leitplanken](concepts/09_deterministische-leitplanken.md) | [Route „Risiken prüfen“](CONTEXT.md#route-risiken-prüfen) |
| Alle Konzepte | [concepts/_index.md](concepts/_index.md) | einzelne Notiz |
| Struktur & Links | [ICM-Viewer](_meta/viz.html) | aus Markdown-Links erzeugt; [graph.jsonl](_meta/graph.jsonl) |
| Inhaltliche Zusammenhänge | [Sinn-Graph](_meta/beziehungen.html) | kuratierte [Sinnschicht](_meta/beziehungen.md) |
| Beleg für eine Zahl | [claims/_index.md](claims/_index.md) | Claim → Quelle → ggf. Rohauszug |
| Quelle ergänzen | [sources/CONTEXT.md](sources/CONTEXT.md) | Vorlage kopieren, Rohauszug speichern, Index bauen |
| Konzept ergänzen | [concepts/CONTEXT.md](concepts/CONTEXT.md) | Vorlage kopieren, verlinken, Index bauen |
| Wissen pflegen | [pflege/CONTEXT.md](pflege/CONTEXT.md) | Vorgang anlegen → 01_analyse → Freigabe → 02_anwenden |
| Zustand prüfen | [Prüfbericht](_meta/check.md) | [_meta/schema.md](_meta/schema.md), dann ggf. `python -I _tools/check.py` |
| Pilot testen (Eingang → Entscheidung → Abschluss) | [Pilot-Einstieg](_pilot/AGENTS.md) | [Pilot-Landkarte](_pilot/CONTEXT.md), dann Eingang füllen oder Lauf starten |

## Spielregeln

Die Gate-Regeln stehen bewusst hier: Sie gelten, bevor weitere Dateien gelesen werden.

- Lade nur, was die Aufgabe braucht: diese Datei, den Vertrag des Regals und
  höchstens die genannten Notizen. Nicht den ganzen Workspace lesen.
- Ein Konzept = eine Idee. Zahlen und Außenaussagen liegen in `claims/`, Rohtexte
  in `sources/raw/`. Links statt Kopien; ein Fakt hat einen Ort.
- Inhaltliche Abhängigkeiten stehen typisiert im [Beziehungsregister](_meta/beziehungen.md);
  „Verwandte Konzepte“ am Notizende sind nur Navigationshilfen.
- Der [ICM-Viewer](_meta/viz.html) wird aus Markdown-Links erzeugt; die typisierte
  Sinnebene ist redaktionell und keine automatische Ableitung aus Ordnern.
- Semantische Änderungen am Bestand laufen über die [Pflege-Pipeline](pflege/CONTEXT.md);
  erst Analyse, dann dokumentierte Freigabe, dann Anwendung und Prüfung.
- Menschliche Gates werden in jedem Chat vorgelegt, auch bei anderem Auftrag:
  spätestens am Ende der Antwort, mit Links, Revision, Kurzfassung und A/B/C.
  Eine Erwähnung genügt nicht. Stand: [_meta/entscheidungen.md](_meta/entscheidungen.md).
  Vorher prüfen, ob der Vorschlag noch zum Bestand passt, sonst darauf hinweisen.
  Ohne dokumentierte Antwort nichts anwenden; der Agent gibt nie selbst frei.
  Nach der Freigabe darf er die nächste Stufe im selben Lauf ausführen oder
  delegieren. Einzelheiten: [Pflegevertrag](pflege/CONTEXT.md#entscheidungsdialog).
- Keine Fakten erfinden: Fehlt ein Beleg, bleibt die Aussage als Lücke markiert.
- Vor Änderungen die passende Vorlage aus `_templates/` verwenden. Danach die
  Befehle unter [Prüfung und Pflege](CONTEXT.md#prüfung-und-pflege) ausführen.
- Erzeugte Dateien werden nie von Hand bearbeitet.
- Geltung: Momentaufnahme vom 2026-12-20. Quellen können sich ändern; jede
  Quellennotiz nennt Datum und Grenzen.
