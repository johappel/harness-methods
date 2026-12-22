---
type: pflege-analyse
id: 2026-12-22-beziehungen-der-produktabsicht-ergaenzen
status: vorschlag
analysiert: 2026-12-22
auftrag: "../../anfragen/2026-12-22-beziehungen-der-produktabsicht-ergaenzen.md"
---
# Pflegeanalyse: Beziehungen der Produktabsicht ergaenzen

## 1. Einordnung

Änderung an der kuratierten Sinnebene. Keine neue Quelle, kein neuer Claim, kein
neues Konzept: Die vorgeschlagenen Beziehungen stützen sich auf Text, der in den
Notizen schon steht. Sie sind redaktionelle Aussagen, keine neuen Belege.

## 2. Strukturelle Nachbarschaft (ICM-Linkgraph)

[01 Produktabsicht](../../../concepts/01_produktabsicht.md) verlinkt die
Konzepte 02, 11 und 13, den Claim `ki-als-verstaerker` und die Quelle
`dora-ai-capabilities`. 02, 11 und 13 verlinken zurück. Zu 05 und 10 gibt es
keinen Link in beide Richtungen.

## 3. Inhaltliche Nachbarschaft (kuratierte Sinnebene)

| Von | Typ | Nach |
|---|---|---|
| spec-first | baut_auf | produktabsicht |
| wirkung-statt-output | baut_auf | produktabsicht |
| produktabsicht | verstaerkt | spec-first |

Verantwortung und Sicherheit sind als Querschnittsanliegen bei anderen Konzepten
eingetragen, bei der Produktabsicht nicht. Sicherheit ist bei `spec-first`
eingetragen.

## 4. Vorgeschlagenes Delta

| Datei | Aktion | Inhalt / Bezug |
|---|---|---|
| `_meta/beziehungen.md` | ändern | Vier Zeilen aus Abschnitt 5 anfügen; `aktualisiert: 2026-12-22`. |
| `concepts/01_produktabsicht.md` | ändern | In der Verbindungszeile Links auf 03, 05 und 10 ergänzen; `aktualisiert: 2026-12-22`. Kein weiterer Text. |
| `_meta/graph.jsonl`, `_meta/viz.html` | neu gebaut | Mit `links.py` und `viz.py`. |
| `_meta/beziehungen.html`, `_meta/beziehungen.svg`, `_meta/entscheidungen.md`, `_meta/check.md`, `concepts/_index.md`, `claims/_index.md`, `sources/_index.md` | neu gebaut | Mit `index.py` und `check.py`, nicht von Hand. |
| `log.md` | ändern | Eintrag zum Vorgang. |

## 5. Beziehungsdelta

| Von | Typ | Nach | Warum |
|---|---|---|---|
| `menschliche-verantwortung` | bedacht_in | `produktabsicht` | Ziele setzen und über Risiken entscheiden bleibt Aufgabe des Teams; eine Produktabsicht braucht jemanden, der für sie einsteht. |
| `sicherheit-als-pflichtpruefung` | bedacht_in | `produktabsicht` | Datenschutz- und Sicherheitsrahmen gehören zu den Grenzen, die schon mit der Absicht gezogen werden. |
| `kleine-batches` | verstaerkt | `produktabsicht` | Jede kleine Scheibe gibt Gelegenheit, das Erfolgssignal zu prüfen und die Annahme zu ändern oder zu stoppen. |

| `kontext-kuratierung` | baut_auf | `produktabsicht` | Erst die Absicht sagt, welche Information für einen Auftrag zählt. |

Anhaltspunkte: Konzept 11, „Kurz gesagt“ (erste Zeile); Konzept 01, Schritt 3
(zweite Zeile); Konzept 01, Schritt 5 und Konzept 05, Schritt 1 (dritte Zeile); Konzept 01, „Worum es geht“: erster Filter für jede
Spezifikation und jeden Agentenauftrag (vierte Zeile).

## 6. Nicht ändern / offen

- Die drei bestehenden Beziehungen bleiben.
- Zur vierten Zeile: Die Kette über `spec-first` zeigt den Zusammenhang schon
  mittelbar, und Konzept 03 nennt die Produktabsicht nicht.
- Die zweite Zeile ist die schwächste: Sicherheit ist über `spec-first` schon
  erfasst, Konzept 10 nennt die Produktabsicht nicht.
- Bei der dritten Zeile wäre auch `kleine-batches baut_auf produktabsicht`
  vertretbar (Scheiben liefern Nutzerwert). Vorgeschlagen ist die vorsichtigere
  Fassung.
- Ob der Gedanke auch außerhalb der Softwareentwicklung gilt, ist mit den
  vorhandenen Quellen nicht belegt und bleibt außen vor.

## 7. Aufwand und Risiko

Klein. Register von 62 auf 66 Zeilen, keine Leseroute betroffen. Risiko ist eine
dichtere Karte ohne Erkenntnisgewinn. Nach einem Push auf `main` wird die
öffentliche Beziehungsseite automatisch neu veröffentlicht.

## Übergabe

Der aktuelle Entscheidungsstand dieses Vorschlags steht im Entscheidungsblatt
`../../entscheidungen/2026-12-22-beziehungen-der-produktabsicht-ergaenzen.md`. Die Analyse ist die angebotene Fassung; ihre
Freigabe wird nicht mehr in diesem Dokument eingetragen.
