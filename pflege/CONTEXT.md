# pflege – Agentische Pflege des Wissensbestands

Ein Job: Änderungen am Wissensbestand als nachvollziehbaren, geprüften Vorgang
führen – ohne die inhaltliche Verantwortung an den Agenten abzugeben.

## Wann ein Pflegefall?

- eine neue Quelle, ein neues Konzept, eine neue Methode oder ein neuer Skill
  soll aufgenommen werden;
- ein bestehendes Konzept, ein Claim oder eine Quelle ändert sich;
- eine Quellenänderung berührt Belege, Leserouten oder typisierte Beziehungen;
- eine wiederkehrende Inkonsistenz soll dauerhaft in Regeln oder Prüfungen landen;
- ein offener Befund, eine Lücke oder ein Architektur- oder Prüfkonfigurationsproblem
  wird als Pflegefall angelegt und nicht nur im Chat genannt. Die Übersicht
  `_meta/entscheidungen.md` zeigt jeden nicht abgeschlossenen Vorgang beim nächsten Start.

Reine Tippfehler ohne Wirkung auf Aussagen, Links oder Beziehungen dürfen direkt
korrigiert werden; danach werden die Generatoren neu gebaut und `check.py`
ausgeführt. Ein Pflegefall ist für Änderungen gedacht, deren **Semantik** sich
ändern kann.

## Ablauf

1. **Vorgang anlegen:** `python -I _tools/new_pflegefall.py "Kurzer Titel"`.
   Das Skript kopiert die Vorlage nach `anfragen/<id>.md`. Diese Anfrage ist der
   unveränderliche Eingang und trägt `status: eingegangen`; sie ist keine
   Fortschrittsanzeige.
2. **[01_analyse](01_analyse/CONTEXT.md):** Ein Agent kartiert die strukturelle
   und inhaltliche Nachbarschaft, entwirft das Delta und schreibt
   `01_analyse/output/<id>.md` mit `status: vorschlag`. Zusätzlich legt er das
   Entscheidungsblatt `entscheidungen/<id>.md` an. In dieser Stufe werden keine
   Wissensnotizen geändert.
3. **Entscheidung vorlegen:** Der analysierende Agent legt dem Menschen eine
   knappe Entscheidungsnachricht mit Link zum Entscheidungsblatt und zum
   Vorschlag sowie den Optionen **A genehmigen, B ablehnen, C Frage stellen**
   vor und wartet. Der Ablauf steht unter [Entscheidungsdialog](#entscheidungsdialog).
4. **Freigabe:** Nur eine Person oder ein ausdrücklich benannter, vom
   analysierenden Agenten getrennter Prüf-Agent darf A oder B wählen. Die
   Entscheidung wird für eine bestimmte Revision im Entscheidungsblatt
   dokumentiert. Der analysierende Agent darf seine eigene Analyse nicht
   freigeben.
5. **[02_anwenden](02_anwenden/CONTEXT.md):** Erst mit der dokumentierten
   Freigabe der aktuellen Revision darf ein Agent das Delta umsetzen. Er darf
   diese Stufe selbst ausführen oder an einen Subagenten delegieren. Der Lauf
   baut Linkgraph, Sinngraph und Kataloge neu, lässt `check.py` laufen, schreibt
   `02_anwenden/output/<id>.md` und hängt einen Eintrag an [log.md](../log.md) an.
6. **Nachkontrolle:** automatisch, ohne menschlichen Bestätigungsschritt:
   `python -I _tools/entscheidungen.py nachkontrolle <id>` vergleicht die seit dem
   Stufe-02-Start geänderten Dateien (Manifest) mit dem Delta der Analyse und mit der
   Liste `geaenderte_dateien` im Frontmatter der Stufe-02-Ausgabe (JSON-Liste aller angelegten
   oder geänderten Dateien). Gelistete Dateien liegen im Delta oder bei den Vorgangsdateien;
   geänderte Delta-Dateien stehen in der Liste; alle übrigen Änderungen gelten als fremd und
   werden im Verlauf vermerkt, blockieren aber nicht. Danach führt sie `check.py` sowie
   `pruefen` aus. Manifeste ohne `nachkontrolle_version` (vor dieser Regel gestartet) werden
   weiterhin gegen das Delta geprüft, wobei jede Fremdänderung blockiert. Bestehen alle Prüfungen, wird der Fall `umgesetzt`;
   sonst `blockiert` mit Grund. Der Mensch greift nur ein, wenn er etwas zu bemängeln
   hat; daraus entsteht ein neuer Vorgang.

## Entscheidungsdialog

Das Entscheidungsblatt `pflege/entscheidungen/<id>.md` ist die einzige Quelle für
den aktuellen Entscheidungszustand eines Falls. Die Anfrage bleibt
`eingegangen`, der Vorschlag bleibt `vorschlag`; beide sind historische
Momentaufnahmen.

In jedem interaktiven Chat, auch mit anderem Auftrag, werden offene Fälle aus
[_meta/entscheidungen.md](../_meta/entscheidungen.md) spätestens am Ende der
Antwort vorgelegt; eine Erwähnung genügt nicht. Vor dem Vorlegen prüfen, ob der
Vorschlag noch zum Bestand passt, sonst darauf hinweisen. Je nach Status:

- **`wartet_auf_freigabe`:** Öffne das Entscheidungsblatt und lege es knapp vor:
  Links auf Blatt und Vorschlag, Kurzfassung, Revision und die drei Optionen.
  Warte auf die Antwort des Menschen. Bei A oder B protokolliere die gewählte
  Entscheidung; bei C die Frage.
- **`rueckfrage_offen`:** Beantworte die offene Rückfrage anhand des Vorschlags
  und der genannten Belege, halte Frage und Antwort im Entscheidungsblatt fest
  und lege die Entscheidung danach **erneut** vor. Ändert die Antwort den
  Vorschlag, gilt eine neue Revision.
- **`freigegeben` oder `in_anwendung`:** Keine neue Freigabe einholen. Die
  dokumentierte Freigabe gilt für genau die vermerkte Revision; setze Stufe 02
  fort oder delegiere sie nach ihrem Vertrag.
- **`blockiert`:** Grund nennen und auf Klärung warten; nichts eigenmächtig
  weiterführen.

Der Agent trifft die Entscheidung nicht selbst; er protokolliert nur die
ausdrückliche Wahl des Menschen. Der sichere Weg für Zustandsänderungen ist:

```powershell
python -I _tools/entscheidungen.py frage <id> --von "<Name>" --text "<Frage>"
python -I _tools/entscheidungen.py antwort <id> --text "<Antwort>"
python -I _tools/entscheidungen.py freigeben <id> --von "<Name>"
python -I _tools/entscheidungen.py ablehnen <id> --von "<Name>" --text "<Grund>"
python -I _tools/entscheidungen.py start <id>
python -I _tools/entscheidungen.py abschluss <id> --status umgesetzt
```

`antwort` berechnet den Hash des Vorschlags neu. Hat sich das Analyse-Dokument
geändert, erhöht das Skript die Revision, setzt den Status zurück auf
`wartet_auf_freigabe` und die Entscheidung muss erneut vorgelegt werden. Ohne
Änderung bleibt die Revision gleich. Nach jeder Zustandsänderung wird
`_meta/entscheidungen.md` neu geschrieben. Ist gerade kein Agent aktiv, wird
kein Skript ausgeführt und nichts startet von selbst: Der nächste Mensch oder
Agent nimmt den Faden über das Entscheidungsblatt wieder auf.

## Status aus Dateien

- `entscheidungen/<id>.md` mit `status: wartet_auf_freigabe` → der Mensch muss
  entscheiden. Der Agent legt die drei Optionen vor.
- `entscheidungen/<id>.md` mit `status: rueckfrage_offen` → eine Frage ist
  festgehalten und noch nicht beantwortet; Stufe 02 ist gesperrt.
- `entscheidungen/<id>.md` mit `status: freigegeben` → genaue Revision ist
  freigegeben, Stufe 02 noch nicht gestartet.
- `entscheidungen/<id>.md` mit `status: in_anwendung` → Stufe 02 läuft oder muss
  fortgesetzt werden.
- `entscheidungen/<id>.md` mit `status: umgesetzt` oder `blockiert` → Ergebnis
  der Anwendung; Details und Nachweis stehen im 02-Output beziehungsweise im
  genannten Grund.
- `entscheidungen/<id>.md` mit `status: abgelehnt` → keine Anwendung.

Die beiden vor Einführung des Entscheidungsblatts abgeschlossenen Fälle wurden
mit Entscheidungsblättern (`umgesetzt`) nachgetragen. Ihre historischen
Analyse-Dokumente enthalten noch den damaligen Freigabeabschnitt; für den
aktuellen Zustand ist das Entscheidungsblatt maßgeblich.

## Inputs und Referenzen

- Vorlagen: `../_templates/pflege-auftrag.md`, `../_templates/pflege-analyse.md`,
  `../_templates/pflege-entscheidung.md`, `../_templates/pflege-ergebnis.md`.
- Regeln: `../_meta/schema.md`, `../_meta/beziehungen.md`.
- Struktur: `../_meta/graph.jsonl`, `../_meta/viz.html`.
- Prüfung: `../_tools/check.py`, `../_tools/entscheidungen.py`.
- Erzeugte Ansicht offener Entscheidungen: `../_meta/entscheidungen.md`.

## Grenzen

Die Pipeline automatisiert **Zuarbeit und mechanische Konsistenz**, nicht
inhaltliche Wahrheit. Sie darf Belege prüfen, formulieren und Änderungen
vorschlagen; typisierte Beziehungen bleiben redaktionelle Entscheidungen. Kein
Agent darf eine Änderung ohne dokumentierte Freigabe anwenden oder die Freigabe
selbst erteilen. Jeder Lauf endet an einer Prüfung durch Skript, Mensch oder
einen getrennt benannten Prüf-Agenten. Die Entscheidungsnachricht und die
Delegation an einen Subagenten setzen einen aktiven menschlichen oder vom
Harness ausgelösten Agentenlauf voraus; ein Dateistatus allein startet nichts.

## Ordner, Abweichungen und Endzustände

- `anfragen/` enthält die unveränderlichen Eingänge, `entscheidungen/` je Fall ein
  Entscheidungsblatt. Beide haben bewusst keine eigene `CONTEXT.md`:
  `_tools/entscheidungen.py` liest dort jede `*.md` als Vorgang.
- **Abweichung vom ICM-Kontextbudget:** Die Stufen laden nach grober Schätzung mehr
  als die empfohlenen 8.000 Tokens, weil Freigabeprüfung und Beziehungsabgleich
  Vertrag, Vorschlag und Regeln gemeinsam brauchen.
- `blockiert` ist ein historischer Endzustand. Er sagt nicht, ob der Punkt noch
  offen ist; ein Folgefall kann ihn erledigt haben (siehe `../log.md`). Stellt ein
  Mensch das fest, wird der Fall markiert und verschwindet aus der Übersicht; Status
  und Verlauf bleiben. Der Agent markiert nur auf ausdrückliche Wahl des Menschen:
  `python -I _tools/entscheidungen.py erledigt <id> --von "<Name>" --text "<Grund>" [--durch <Fall-ID>]`
