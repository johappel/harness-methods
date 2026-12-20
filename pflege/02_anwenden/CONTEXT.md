# 02_anwenden – Freigegebenes Delta kontrolliert einarbeiten

Ein Job: Genau das freigegebene Delta umsetzen, die erzeugten Graphen und
Kataloge neu bauen, prüfen und den Abschluss dokumentieren.

## Inputs

- Working: `../anfragen/<id>.md` und `../01_analyse/output/<id>.md`.
- Reference: `../../_meta/schema.md`, `../../_meta/beziehungen.md`,
  `../../log.md`, `../../_templates/pflege-ergebnis.md` sowie die im Delta
  genannten Notizen und Vorlagen.

Nicht laden: nicht betroffene Notizen oder alte Vorgänge.

## Process

1. **Gate prüfen:** Im Abschnitt `## Freigabe` der Analyse muss
   `entscheidung: freigegeben` stehen; `freigegeben_von` und `freigegeben_am`
   müssen gefüllt sein. Fehlt das, gib `blockiert` zurück und ändere nichts.
2. **Nur das Delta anwenden:** Quellen zuerst (Rohauszug, Quellennotiz), dann
   Claims mit Beleg, Prüfung und Grenzen, dann Konzeptnotizen nach Vorlage.
   Danach die freigegebenen Zeilen im Beziehungsregister, Routen und Einstiege
   nur, soweit im Delta vorgesehen. Abweichungen vom Plan führen zum Stopp und
   werden im Ergebnis festgehalten – keine stillen Zusatzänderungen.
3. **Generiertes nicht von Hand ändern:** `_index.md`, `_meta/check.md`,
   `_meta/graph.jsonl`, `_meta/viz.html`, `_meta/beziehungen.html/.svg` und
   Vorschaubilder entstehen aus den Quellen.
4. **Neu bauen und prüfen:**

   ```powershell
   python -I _tools/links.py --skip sources --skip claims --skip _meta --skip pflege --graph _meta/graph.jsonl
   python -I _tools/viz.py _meta/graph.jsonl -o _meta/viz.html
   python -I _tools/index.py
   python -I _tools/check.py
   ```

   `_meta/check.md` muss mit `pass` beginnen. Schlägt die Prüfung fehl, die
   Ursache in den Quellen beheben und erneut bauen; niemals die Prüfung umgehen.
5. **Abschluss dokumentieren:** Kurzen Eintrag unter `## YYYY-MM-DD — <id>`
   an `../../log.md` anhängen (Änderung, Dateien, Prüfergebnis). Ergebnis nach
   `output/<id>.md` schreiben: `status: umgesetzt` bei bestandener Prüfung,
   sonst `status: blockiert` mit Grund; keine erfundene Erledigung.

## Outputs

- geänderte oder neue Wissensdateien gemäß Freigabe,
- neu gebaute Kataloge, Graphen und Visualisierungen,
- `output/<id>.md` (Ergebnis und Abweichungen),
- ein Eintrag in `log.md`.

## Check

- `_meta/check.md` beginnt mit `pass`; alle Pflichtfelder, Links, Zitate,
  Beziehungen und Graphabgleiche sind grün.
- Ein Mensch oder der getrennte Prüf-Agent vergleicht den sichtbaren Diff mit
  der freigegebenen Analyse. Weicht die Umsetzung ab, bleibt das Ergebnis
  `blockiert`, bis der Unterschied geklärt ist.
