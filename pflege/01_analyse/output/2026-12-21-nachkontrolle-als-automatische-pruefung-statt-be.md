---
type: pflege-analyse
id: 2026-12-21-nachkontrolle-als-automatische-pruefung-statt-be
status: vorschlag
analysiert: 2026-12-21
auftrag: "../../anfragen/2026-12-21-nachkontrolle-als-automatische-pruefung-statt-be.md"
---
# Pflegeanalyse: Nachkontrolle als automatische Prüfung statt Bestätigung

## 1. Einordnung

Änderung eines Prozessschritts, keine Wissensänderung. Der Nutzer hat geklärt, was
Nachkontrolle umfassen soll: kein Bestätigungsvermerk, sondern eine automatische Prüfung.
Der Mensch greift nur ein, wenn er etwas zu bemängeln hat. Der Vertrag beschreibt heute
einen menschlichen oder agentischen Diff-Vergleich ohne mechanische Grundlage, und die
Umsetzungen vom 2026-12-21 haben den Schritt als offenen Vermerk in Fließtext
geführt. Ein Werkzeug fehlt, das den Zustand entscheidet.

## 2. Strukturelle Nachbarschaft (ICM-Linkgraph)

Betroffene Notizen: `pflege/CONTEXT.md` (Schritt 6 und Entscheidungsdialog),
`pflege/02_anwenden/CONTEXT.md` (Check), `_tools/entscheidungen.py` (Zustandsübergang
`abschluss`). Keine Konzeptknoten betroffen. Die Routen bleiben unverändert.

## 3. Inhaltliche Nachbarschaft (kuratierte Sinnebene)

Im Register betrifft das die Zeilen zu `menschliche-verantwortung` (bedacht_in
`ausfuehrbare-pruefungen`: Prüfung ersetzt kein menschliches Urteil) und
`ausfuehrbare-pruefungen` (bedacht_in ICM: ein belastbares Fertig-Signal). Die
automatische Prüfung stützt das Fertig-Signal; das Urteil über Abweichungen bleibt beim
Menschen. Keine Zeile ändert sich.

## 4. Vorgeschlagenes Delta

| Datei | Aktion | Inhalt / Bezug |
|---|---|---|
| `pflege/CONTEXT.md` | ändern | Schritt 6 neu: Nachkontrolle ist eine automatische Prüfung (siehe Abschnitt 5). Entfällt: menschlicher oder agentischer Diff-Vergleich als Pflichtschritt. Der Entscheidungsdialog nennt Zustände nur noch mit Bedeutung. |
| `pflege/02_anwenden/CONTEXT.md` | ändern | Abschnitt „Check“ nennt die Prüfungen aus Abschnitt 5 statt „Ein Mensch oder der getrennte Prüf-Agent vergleicht den Diff“. |
| `_tools/entscheidungen.py` | ändern | Neuer Befehl `nachkontrolle <id>`. Er vergleicht die tatsächlich geänderten Dateien mit dem freigegebenen Delta, führt `check.py` und `pruefen` aus und setzt bei Erfolg `umgesetzt`, sonst `blockiert` mit Grund. |
| `_meta/entscheidungen.md` | neu erzeugt | Über `python -I _tools/entscheidungen.py liste`. |
| `pflege/02_anwenden/output/…` und `log.md` der zwei abgeschlossenen Fälle | nicht ändern | Keine rückwirkende Änderung; die dort stehenden Fließtext-Vermerke bleiben als historische Momentaufnahme. |

## 5. Beziehungsdelta

Keine Zeile im Register. Es entsteht keine neue inhaltliche Beziehung.

## 6. Nicht ändern / offen

- **Nicht ändern:** Die Freigabe bleibt menschlich. Nachkontrolle entscheidet nie über
  eine Freigabe, nur über den Abschluss der Umsetzung.
- **Offen, Entscheidung nötig:** Wie das Delta mit dem tatsächlichen Umfang verglichen wird.
  Option 1 (empfohlen): Beim Befehl `freigeben` wird ein Manifest mit Hashes aller Dateien in
  den Wissensbereichen gespeichert. Nachkontrolle vergleicht den aktuellen Stand mit dem
  Manifest; Abweichungen außerhalb des Deltas blockieren. Funktioniert auch bei unsauberem
  Arbeitsbaum. Option 2: Git-Diff gegen einen Freigabe-Commit. Setzt einen sauberen
  Arbeitsbaum zur Freigabe voraus, was der Bestand heute nicht erzwingt.
- **Offen:** Ob die Prüfung `check.py` allein genügt oder zusätzlich die Linkprüfung aus
  dem Vorgang `2026-12-21-pruefkonfiguration-links-py-befunde-im-gate` verlangt. Die
  Entscheidung dort beeinflusst diesen Schritt.

## 7. Aufwand und Risiko

Zwei Vertragsabschnitte und ein Befehl in `entscheidungen.py`. Risiko: ein zu grobes Manifest
blockiert legitime Änderungen; ein zu feines Manifest erfordert Pflege. Option 1 mit
Ausnahmeliste für `_meta/` (generiert) reduziert beides.

## Übergabe

Der aktuelle Entscheidungsstand steht im
[Entscheidungsblatt](../../entscheidungen/2026-12-21-nachkontrolle-als-automatische-pruefung-statt-be.md).
Die Analyse ist die angebotene Fassung; ihre Freigabe wird nicht in diesem Dokument eingetragen.
