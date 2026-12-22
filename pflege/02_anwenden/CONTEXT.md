# 02_anwenden – Freigegebenes Delta kontrolliert einarbeiten

Ein Job: Genau das freigegebene Delta umsetzen, die erzeugten Graphen und
Kataloge neu bauen, prüfen und den Abschluss dokumentieren.

## Inputs

- Working: `../anfragen/<id>.md`, `../01_analyse/output/<id>.md` und das
  führende Entscheidungsblatt `../entscheidungen/<id>.md`.
- Reference: `../../_meta/schema.md`, `../../_meta/beziehungen.md`,
  `../../log.md`, `../../_templates/pflege-ergebnis.md` sowie die im Delta
  genannten Notizen und Vorlagen.

`log.md` nur am Ende ergänzen, nicht lesen. Aus `beziehungen.md` nur die
betroffenen Zeilen lesen.

Nicht laden: nicht betroffene Notizen oder alte Vorgänge.

## Process

1. **Gate prüfen:** Im Entscheidungsblatt muss `status: freigegeben` oder
   `status: in_anwendung` stehen. `entschieden_von` und `entschieden_am` müssen
   gefüllt sein, `freigegeben_fuer_revision` muss der aktuellen `revision`
   entsprechen und `vorschlag_sha256` zum aktuellen Analyse-Dokument passen.
   Ist das nicht erfüllt, wird nichts geändert und der Lauf meldet `blockiert`.
   Vor der ersten Änderung `status: freigegeben` mit
   `python -I _tools/entscheidungen.py start <id>` auf `in_anwendung` setzen.
2. **Delegation:** Der Orchestrator darf diese Stufe an einen Subagenten
   delegieren. Der Subagent liest denselben Vertrag und dieselben Inputs; er darf
   nur das freigegebene Delta umsetzen und keine Entscheidung erweitern oder neu
   treffen. Die dokumentierte Freigabe bleibt die Grenze seines Auftrags.
3. **Nur das Delta anwenden:** Quellen zuerst (Rohauszug, Quellennotiz), dann
   Claims mit Beleg, Prüfung und Grenzen, dann Konzeptnotizen nach Vorlage.
   Danach die freigegebenen Zeilen im Beziehungsregister, Routen und Einstiege
   nur, soweit im Delta vorgesehen. Abweichungen vom Plan führen zum Stopp und
   werden im Ergebnis festgehalten – keine stillen Zusatzänderungen. Die
   Analysefassung und das Entscheidungsblatt werden dabei nicht inhaltlich
   umgeschrieben.
4. **Generiertes nicht von Hand ändern:** `_index.md`, `_meta/check.md`,
   `_meta/graph.jsonl`, `_meta/viz.html`, `_meta/beziehungen.html/.svg`,
   `_meta/entscheidungen.md` und Vorschaubilder entstehen aus den Quellen.
5. **Neu bauen und prüfen:**

   ```powershell
   python -I _tools/index.py
   python -I _tools/links.py --skip sources --skip claims --skip _meta --skip pflege --graph _meta/graph.jsonl
   python -I _tools/viz.py _meta/graph.jsonl -o _meta/viz.html
   python -I _tools/entscheidungen.py pruefen
   python -I _tools/check.py
   ```

   `_meta/check.md` muss mit `pass` beginnen. Schlägt die Prüfung fehl, die
   Ursache in den Quellen beheben und erneut bauen; niemals die Prüfung umgehen.
6. **Abschluss dokumentieren:** Kurzen Eintrag unter `## YYYY-MM-DD — <id>`
   an `../../log.md` anhängen (Änderung, Dateien, Prüfergebnis). Ergebnis nach
   `output/<id>.md` schreiben: `status: umgesetzt` bei bestandener Prüfung,
   sonst `status: blockiert` mit Grund. Danach den Zustand des Falls mit
   `python -I _tools/entscheidungen.py abschluss <id> --status umgesetzt`
   beziehungsweise `--status blockiert` nachziehen und `python -I _tools/check.py`
   erneut laufen lassen. Keine erfundene Erledigung.

## Outputs

- geänderte oder neue Wissensdateien gemäß Freigabe,
- neu gebaute Kataloge, Graphen und Visualisierungen,
- `output/<id>.md` (Ergebnis und Abweichungen),
- ein Eintrag in `log.md`,
- aktualisiertes Entscheidungsblatt (`umgesetzt` oder `blockiert`).

## Check

- `_meta/check.md` beginnt mit `pass`; alle Pflichtfelder, Links, Zitate,
  Beziehungen und Graphabgleiche sind grün. `_meta/entscheidungen.md` ist aktuell.
- Die Nachkontrolle ist automatisch (`python -I _tools/entscheidungen.py nachkontrolle <id>`).
  Sie prüft, dass nur Dateien aus dem Delta, erzeugte Dateien und der Fall selbst geändert
  wurden, und dass `check.py` sowie `pruefen` bestehen. Ein menschlicher Vermerk ist nicht
  nötig; Beanstandungen führen zu einem neuen Vorgang.
