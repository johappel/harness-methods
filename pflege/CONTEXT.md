# pflege – Agentische Pflege des Wissensbestands

Ein Job: Änderungen am Wissensbestand als nachvollziehbaren, geprüften Vorgang
führen – ohne die inhaltliche Verantwortung an den Agenten abzugeben.

## Wann ein Pflegefall?

- eine neue Quelle, ein neues Konzept, eine neue Methode oder ein neuer Skill
  soll aufgenommen werden;
- ein bestehendes Konzept, ein Claim oder eine Quelle ändert sich;
- eine Quellenänderung berührt Belege, Leserouten oder typisierte Beziehungen;
- eine wiederkehrende Inkonsistenz soll dauerhaft in Regeln oder Prüfungen landen.

Reine Tippfehler ohne Wirkung auf Aussagen, Links oder Beziehungen dürfen direkt
korrigiert werden; danach werden die Generatoren neu gebaut und `check.py`
ausgeführt. Ein Pflegefall ist für Änderungen gedacht, deren **Semantik** sich
ändern kann.

## Ablauf

1. **Vorgang anlegen:** `python -I _tools/new_pflegefall.py "Kurzer Titel"`.
   Das Skript kopiert die Vorlage nach `anfragen/<id>.md` und setzt `status: neu`.
2. **[01_analyse](01_analyse/CONTEXT.md):** Ein Agent kartiert die strukturelle
   und inhaltliche Nachbarschaft, entwirft das Delta und schreibt
   `01_analyse/output/<id>.md` mit `status: wartet_auf_freigabe`. In dieser Stufe
   werden keine Wissensnotizen geändert.
3. **Freigabe:** Eine Person oder ein ausdrücklich benannter, vom analysierenden
   Agenten getrennter Prüf-Agent trägt im Abschnitt `## Freigabe` der Analyse
   `entscheidung: freigegeben`, `freigegeben_von` und `freigegeben_am` ein.
   Der analysierende Agent darf seine eigene Analyse nicht freigeben.
4. **[02_anwenden](02_anwenden/CONTEXT.md):** Ein Agent setzt ausschließlich das
   freigegebene Delta um, baut Linkgraph, Sinngraph und Kataloge neu, lässt
   `check.py` laufen, schreibt `02_anwenden/output/<id>.md` und hängt einen
   Eintrag an [log.md](../log.md) an.
5. **Nachkontrolle:** Ein Mensch oder der getrennte Prüf-Agent vergleicht den
   Diff mit der freigegebenen Analyse. Bei Abweichung wird der Vorgang nicht als
   `umgesetzt` abgeschlossen.

## Status aus Dateien

- `anfragen/<id>.md` mit `status: neu` → noch nicht analysiert.
- `01_analyse/output/<id>.md` mit `status: wartet_auf_freigabe` → wartet auf
  Entscheidung; `## Freigabe` ist noch `offen`.
- `02_anwenden/output/<id>.md` mit `status: umgesetzt` oder `blockiert` → Ergebnis.
- Der jüngste Zustand steht immer im Output der späteren Stufe, nicht in einem
  separaten Dashboard.

## Inputs und Referenzen

- Vorlagen: `../_templates/pflege-auftrag.md`, `../_templates/pflege-analyse.md`,
  `../_templates/pflege-ergebnis.md`.
- Regeln: `../_meta/schema.md`, `../_meta/beziehungen.md`.
- Struktur: `../_meta/graph.jsonl`, `../_meta/viz.html`.
- Prüfung: `../_tools/check.py`.

## Grenzen

Die Pipeline automatisiert **Zuarbeit und mechanische Konsistenz**, nicht
inhaltliche Wahrheit. Sie darf Belege prüfen, formulieren und Änderungen
vorschlagen; typisierte Beziehungen bleiben redaktionelle Entscheidungen. Kein
Agent darf eine Änderung ohne dokumentierte Freigabe anwenden oder die Freigabe
selbst erteilen. Jeder Lauf endet an einer Prüfung durch Skript, Mensch oder
einen getrennt benannten Prüf-Agenten.
