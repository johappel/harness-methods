---
type: pflege-analyse
id: 2026-12-22-dora-roi-bericht-2026-aufnehmen
status: vorschlag
analysiert: 2026-12-22
auftrag: "../../anfragen/2026-12-22-dora-roi-bericht-2026-aufnehmen.md"
---
# Pflegeanalyse: DORA-ROI-Bericht 2026 aufnehmen

## 1. Einordnung

Neue Quelle, kein neues Konzept. Der Bericht liefert ein Rechenmodell zur Wirkungsmessung; diese Idee trägt bereits Konzept 13. Er ist ein Anbieterbericht (Google Cloud DORA und das Beratungsteam delta), 60 PDF-Seiten, CC BY-NC-SA 4.0, Version 2026.1. Zitate wurden laut Bericht im Februar 2026 abgerufen; die PDF-Datei ist auf den 2026-04-21 datiert. Ein Veröffentlichungsdatum nennt der Text nicht.

## 2. Strukturelle Nachbarschaft (ICM-Linkgraph)

Konzept 13 verlinkt auf 01, 05, 11, 12, die Claims zu Verstärker, Durchsatz/Instabilität, Vertrauen und Harness-Einzelfall sowie vier Quellen. `graph.jsonl` wurde nicht zusätzlich ausgewertet.

## 3. Inhaltliche Nachbarschaft (kuratierte Sinnebene)

`wirkung-statt-output` baut_auf `produktabsicht`; `menschliche-verantwortung` wird bedacht_in 13; `kleine-batches` verstaerkt und spannt 13. Der Bericht bestätigt diese Zeilen, begründet aber keine neue.

## Befund aus dem Bericht

Beispielrechnung (fiktive Organisation, 500 Personen; Seiten nach der Zählung im Bericht):

| Posten | Betrag | Annahme |
|---|---|---|
| Werkzeuge, Schulung, Infrastruktur | 5.065.000 $ | davon Schulung 9.600 $ je Person |
| J-Kurve (Lehrgeld) | 3.300.000 $ | 15 % Produktivitätsverlust, 3 Monate |
| Freiwerdende Kapazität | 11.000.000 $ | 12,5 % Netto-Zeitgewinn x 176.000 $ x 500 |
| Zusätzliche Features | 990.000 $ | 56 statt 50, 33 % erfolgreich, je 0,5 % von 100 Mio. $ |
| Ausfallkosten | -344.000 $ | Change Failure Rate 6 % statt 5 % |
| Ergebnis | ROI 39 %, Amortisation 0,7 Jahre | nur erstes Jahr |

Eigene Nachrechnung (nicht im Bericht): Die Zahlen sind in sich stimmig. 11,0 von 11,646 Mio. $ (94 %) stammen aus der freiwerdenden Kapazität. Ohne diesen Posten steht ein Wert von 0,646 Mio. $ gegen 8,365 Mio. $ Investition, also rund -92 % ROI. Der Bericht rät selbst von Stellenabbau ab und bucht den Posten als vermiedene Neueinstellungen. Geldwirksam ist er nur, wenn diese Einstellungen sonst erfolgt wären (eigene Folgerung).

Weitere Grenzen: Der Bericht nennt die Rechnung eine Schätzung mit hoher Unsicherheit; Tiefe und Dauer der J-Kurve bezeichnet er als nicht vorhersagbar. Die Kurve ist ein Denkmodell, keine gemessene Verlaufskurve. Er zitiert Fremdzahlen (35–40 % Gewinn bei Greenfield, oft höchstens 10 % bei Brownfield; 727 % ROI bei Google-Cloud-Kunden), die hier nicht an den Originalen geprüft sind und nicht übernommen werden.

## 4. Vorgeschlagenes Delta

| Datei | Aktion | Inhalt / Bezug |
|---|---|---|
| `sources/dora-roi-2026.md` | neu | Quellennotiz mit Anbieterinteresse, Versionsstand und Grenzen |
| `sources/raw/dora-roi-2026.md` | neu | wörtliche Auszüge: J-Kurve, Methodenhinweis, Unvorhersagbarkeit, Headcount, Beispielrechnung; mit Lizenzangabe |
| `claims/dora-roi-j-kurve.md` | neu | DORA erwartet einen vorübergehenden Einbruch mit offener Tiefe und Dauer; Beleglage begrenzt |
| `claims/dora-roi-beispielrechnung.md` | neu | 39 % ist ein Rechenbeispiel aus Annahmen, kein Messergebnis; der 94-%-Anteil als eigene Nachrechnung gekennzeichnet; Beleglage begrenzt |
| `concepts/13_wirkung-statt-output.md` | ändern | Abschnitt zum ROI: Lehrgeld einplanen, Annahmen offenlegen, mit und ohne Kapazitätsposten rechnen (eigener Praxisvorschlag), Szenarien; `quellen` und Verbindungen ergänzen |
| `.gitignore` | ändern | `sources/raw/*.pdf`: das 49-MB-PDF bleibt lokal und kommt nicht ins Repo |
| erzeugte Kataloge und Graphen | ändern | durch die Generatoren |

## 5. Beziehungsdelta

Keines.

## 6. Nicht ändern / offen

- Kein neues Konzept, keine Änderung an Leserouten.
- Der Online-Rechner (dora.dev/ai/roi/calculator) wurde nicht geprüft; geprüft ist die Beispielrechnung im Anhang.
- Offen: genaues Veröffentlichungsdatum (Quellennotiz führt 2026-04 als Stand der Datei).

## 7. Aufwand und Risiko

Vier neue und zwei geänderte Dateien plus erzeugte Dateien. Risiko: Die 39 % werden als Versprechen gelesen; der Claim schließt das ausdrücklich aus.

## Übergabe

Der aktuelle Entscheidungsstand steht im Entscheidungsblatt `../../entscheidungen/2026-12-22-dora-roi-bericht-2026-aufnehmen.md`.
