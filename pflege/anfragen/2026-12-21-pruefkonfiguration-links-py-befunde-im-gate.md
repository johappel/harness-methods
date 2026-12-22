---
type: pflege-auftrag
id: 2026-12-21-pruefkonfiguration-links-py-befunde-im-gate
titel: "Prüfkonfiguration: links.py-Befunde im Gate"
status: eingegangen
erstellt: 2026-12-21
ausloeser: "Nutzerhinweis 2026-12-21: Architektur- oder Prüfkonfigurationsprobleme sollen als Vorgang mit genehmigungsfähigem Lösungsvorschlag geführt werden. Auslöser: check.py ist grün, während links.py drei defekte Verweise in _pilot/ meldet."
betroffen: [ausfuehrbare-pruefungen, deterministische-leitplanken]
---
# Pflegeauftrag: Prüfkonfiguration – links.py-Befunde im Gate

## Auslöser und Beobachtung

`python -I _tools/check.py` besteht (0 Fehler), während
`python -I _tools/links.py --skip sources --skip claims --skip _meta --skip pflege --graph _meta/graph.jsonl`
drei defekte Verweise meldet. Alle drei stehen in `_pilot/`:
`_pilot/Auftraege/20261220-llm-wiki-abgleich/02_bearbeiten/CONTEXT.md` (Eingabe
`01_verstehen/check.md`) sowie `_pilot/Auftraege/_vorlage/02_bearbeiten/CONTEXT.md`
(Eingaben `../01_verstehen/output/verstaendnis.md` und `01_verstehen/check.md`). Die
Vorlage nennt Dateien, die erst bei einem Lauf entstehen. Der Prüfbericht
`_meta/check.md` behauptet dennoch, Links und Anker seien geprüft.

## Gewünschte Wirkung

- Das Gate sagt die Wahrheit: Entweder meldet `check.py` die Linkbefunde, oder die
  Ausnahmen sind ausdrücklich dokumentiert.
- Vorlagenpfade, die erst zur Laufzeit entstehen, werden von der Linkprüfung als
  Vorlagen erkannt und nicht als Fehler gezählt.
- Die drei Verweise werden nach Freigabe bereinigt oder als Vorlagenausnahme markiert.

Ausdrücklich nicht: Die Verweise still löschen oder das Gate ohne Befund grün schalten.

## Bekannte betroffene Dateien

- `_tools/check.py` (Linkprüfung einbinden oder Ausnahmen regeln)
- `_tools/links.py` (Vorlagen erkennen oder ausnehmen)
- `_pilot/Auftraege/_vorlage/02_bearbeiten/CONTEXT.md`, `_pilot/Auftraege/20261220-llm-wiki-abgleich/02_bearbeiten/CONTEXT.md` (nur nach Freigabe)
- `_meta/check.md` (wird neu erzeugt)

## Grenzen

Der Pilot ist Material des Nutzers. Änderungen darin nur nach Freigabe. Keine Änderung der
Prüfkriterien ohne dokumentierte Entscheidung.
