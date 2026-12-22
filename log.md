# Pflege-Log

Chronologisches Protokoll abgeschlossener Pflegefälle. Einträge werden von
[02_anwenden](pflege/02_anwenden/CONTEXT.md) angehängt; die Prüfung steht im
jeweiligen Vorgang und in [_meta/check.md](_meta/check.md).

## 2026-12-20 — 2026-12-20-agenten-schwaerme-mehr-agenten-nur-fuer-unabhaen

- **Änderung:** Neues Konzept „15 Agenten-Schwärme – Mehr Agenten nur für
  unabhängige Arbeit“ mit neuer Quelle `anthropic-multiagent`, acht Claims,
  fünf typisierten Beziehungen und Routenverweisen; `_tools/index.py` um zwei
  Darstellungseinträge für den neuen Knoten ergänzt (Nachtrag vom getrennten
  Prüf-Agenten freigegeben); `CONTEXT.md` nennt 43 Beziehungen, und beide
  Vorschaubilder (`_meta/beziehungen-vorschau.png`, `_meta/viz-vorschau.png`)
  wurden aus den neu gebauten HTML-Dateien neu erzeugt (weiterer Nachtrag).
- **Dateien:** `concepts/15_agenten-schwaerme.md`, `sources/anthropic-multiagent.md`,
  `sources/raw/anthropic-multiagent.md`, die acht Claims in `claims/`, Register,
  `CONTEXT.md`, Konzepte 03 und 14, `_tools/index.py`, neu gebaute Kataloge und
  Visualisierungen.
- **Prüfung:** `python -I _tools/check.py` – PASS: 44 veröffentlichte Notizen,
  40 Blockzitate, 43 typisierte Beziehungen, 15 Konzeptknoten, 0 Fehler.
- **Freigabe:** getrennter Prüf-Agent `pruefer`, 2026-12-20; zwei Auflagen
  erfüllt (achter Claim `schwarm-eval`; Wortlautpräzisierungen).
- **Nachkontrolle:** erste Runde FAIL wegen zweier Altstände (Zahl 38 in
  `CONTEXT.md`, veraltete Vorschaubilder); drei freigegebene Korrekturen
  umgesetzt; abschließende Runde **PASS** durch `pruefer`, 2026-12-20.

## 2026-12-20 — 2026-12-20-icm-als-eigenes-konzept

- **Änderung:** Neues Konzept „16 Interpretable Context Methodology (ICM) –
  Ordnerstruktur als Orchestrierung“ mit neuer Quelle `icm-paper`, vier
  Claims, fünf typisierten Beziehungen und einem Routenverweis; Konzept 14
  verlinkt nun auf das neue Konzept; `_tools/index.py` um zwei
  Darstellungseinträge für den neuen Knoten ergänzt; `CONTEXT.md` nennt
  16 Konzepte und 48 Beziehungen; beide Vorschaubilder aus den neu gebauten
  HTML-Dateien neu erzeugt.
- **Dateien:** `concepts/16_interpretable-context-methodology.md`,
  `sources/icm-paper.md`, `sources/raw/icm-paper.md`, die vier neuen Claims
  in `claims/`, `_meta/beziehungen.md`, `CONTEXT.md`,
  `concepts/14_graph-orchestrierung.md`, `_tools/index.py`, neu gebaute
  Kataloge und Visualisierungen.
- **Prüfung:** `python -I _tools/check.py` – PASS: 50 veröffentlichte Notizen,
  53 Blockzitate, 48 typisierte Beziehungen, 16 Konzeptknoten im Linkgraphen,
  0 Fehler.
- **Freigabe:** getrennter Prüf-Agent `pruefer`, 2026-12-20; drei Auflagen
  erfüllt (alle fünf Prinzipien im Rohauszug; Delegation in Konzept 16 nicht
  ausgeschlossen; Evidenz- und Grenzaussagen als Autorenaussagen attributiert
  und die fünf Schichten an `icm-stufenvertrag` angebunden).
- **Nachkontrolle:** **PASS** durch `pruefer`, 2026-12-20; Delta vollständig,
  keine unfreigegebene Änderung, beide Vorschauen aktuell und visuell geprüft.

## 2026-12-21 — 2026-12-21-forschungsfrage-autoresearch-mechanik-fuer-llm-w

- **Änderung:** Quelle `autoresearch` mit Rohauszug, zwei Claims (Messwert-Schleife; kein Bezug zum LLM-Wiki im Textbestand) und ein Absatz mit zwei Verweisen in Konzept 08 „Wo es endet“.
- **Dateien:** `sources/autoresearch.md`, `sources/raw/autoresearch.md`, `claims/autoresearch-mechanik.md`, `claims/autoresearch-kein-llm-wiki-bezug.md`, `concepts/08_ausfuehrbare-pruefungen.md`, neu gebaute Kataloge und Visualisierungen.
- **Prüfung:** `check.py` PASS (53 Notizen, 57 Blockzitate, 48 Beziehungen, 16 Konzeptknoten, 0 Fehler). `links.py` meldet drei vorhandene defekte Verweise in `_pilot/`, außerhalb dieses Falls.
- **Freigabe:** Joachim, Revision 1, 2026-12-21. Nachkontrolle durch Mensch oder Prüf-Agent ausstehend.

## 2026-12-21 — 2026-12-20-llm-wiki-als-konzept-aufnehmen

- **Änderung:** Konzept 17 `llm-wiki` mit Quelle `llm-wiki` und Rohauszug (fester Gist-Commit `ac46de1`), vier Claims, sechs Beziehungszeilen, Navigationsverweise in 03, 04 und 16, Route und Zähler in `CONTEXT.md`, Darstellungseinträge in `_tools/index.py`.
- **Dateien:** `concepts/17_llm-wiki.md`, `sources/llm-wiki.md`, `sources/raw/llm-wiki.md`, `claims/llm-wiki-*.md` (vier), `_meta/beziehungen.md`, `CONTEXT.md`, `concepts/03_kontext-kuratierung.md`, `concepts/04_repo-als-gedaechtnis.md`, `concepts/16_interpretable-context-methodology.md`, `_tools/index.py`, neu gebaute Kataloge und Visualisierungen.
- **Prüfung:** `check.py` PASS (59 Notizen, 67 Blockzitate, 54 Beziehungen, 17 Konzeptknoten, 0 Fehler). `links.py` meldet die drei vorhandenen defekten Verweise in `_pilot/`.
- **Freigabe:** Joachim, Revision 1, 2026-12-21. Nachkontrolle durch Mensch oder Prüf-Agent ausstehend.

## 2026-12-21 — Pflegevorgänge Nachkontrolle, Übersicht, Prüfkonfiguration

- **Nachkontrolle:** Automatischer Befehl `entscheidungen.py nachkontrolle <id>` mit Manifest beim Start der Stufe 02; Vorgang `nachkontrolle-als-automatische-pruefung-statt-be` umgesetzt.
- **Übersicht:** `render_overview` zeigt alle nicht abgeschlossenen Vorgänge und Anfragen ohne Analyse; Vorgang `offene-punkte-als-vorgaenge-mit-status-beim-sitz` umgesetzt.
- **Prüfkonfiguration:** `check.py` prüft Eingaben über `links.py`; Vorlagen unter `_vorlage/` ausgenommen. Vorgang `pruefkonfiguration-links-py-befunde-im-gate` blockiert: ein Pilot-Verweis (`01_verstehen/check.md`) fehlt; die Entscheidung liegt beim Nutzer.
- **Freigaben:** Joachim, Revision 1, 2026-12-21.

## 2026-12-21 — 2026-12-21-quellenaufnahme-agenten-teams

- **Änderung:** Vier Quellen zu Peer-Koordination und Übergaben (MSEval, MAST, Claude-Code-Agent-Teams-Doku, OpenAI-Handoff-Doku) mit Rohauszügen und Quellennotizen; sechs Claims mit `beleglage: begrenzt`.
- **Dateien:** `sources/raw/` und `sources/` (je vier neue Dateien), `claims/mseval-topologie-streuung.md`, `claims/mast-fehlermodi.md` (eingeschränkt), `claims/mast-systemdesign.md`, `claims/claude-code-teams-experimentell.md`, `claims/claude-code-teams-aufwand.md`, `claims/handoff-verlauf.md`, neu gebaute Kataloge, Graph und Visualisierung.
- **Prüfung:** `check.py` pass (69 Notizen, 77 Blockzitate, 0 Fehler). `links.py`: 0 defekte Verweise.
- **Abweichung:** Claim `mast-fehlermodi` nur mit wörtlich belegten Aussagen (14 Modi, 3 Kategorien). Zählungen je Kategorie und Modusnamen aus Anhang A nicht übernommen, weil Anhang A im Prüflauf nicht zeichengenau gelesen werden konnte. Vorgang `blockiert` bis zur Entscheidung.
- **Freigabe:** Joachim, Revision 1, 2026-12-21.

## 2026-12-21 — 2026-12-21-skills-as-folders-als-methode-aufnehmen

- **Änderung:** keine. Stufe 02 gestartet, dann wegen einer Abweichung im freigegebenen Delta angehalten.
- **Abweichung:** Claim `skills-zero-boilerplate` ist im Delta genannt, seine Quelle (eingefügter Text) ist als „nicht anlegen“ markiert. Ohne Quelle kein Claim.
- **Prüfung:** siehe Abschlusslauf des Vorgangs; keine Wissensdatei geändert.
- **Freigabe:** Joachim, Revision 2, 2026-12-21.

## 2026-12-21 — 2026-12-21-mast-anhang-a-aus-v1-belegen

- **Änderung:** Anhang-A-Zählungen der MAST-Fassung v1 (5, 6, 3 Fehlermodi je Kategorie) als eigener Rohauszugsabschnitt `anhang-a-v1` und als neuer Claim `mast-kategorien-v1` (`beleglage: begrenzt`). Der Claim `mast-fehlermodi` bleibt auf v3 beschränkt und verweist darauf.
- **Dateien:** `sources/raw/mast-fehlertaxonomie.md`, `sources/mast-fehlertaxonomie.md`, `claims/mast-kategorien-v1.md` (neu), `claims/mast-fehlermodi.md`, neu gebaute Kataloge, Graph und Visualisierung.
- **Prüfung:** Volltextprüfung der drei Zählsätze und der Überschriften A.1 bis A.3 durch einen getrennten Prüflauf (wörtlich bestätigt). `check.py` pass (70 Notizen, 80 Blockzitate, 0 Fehler). `links.py`: 0 defekte Verweise. `entscheidungen.py pruefen`: 12 konsistent.
- **Freigabe:** Joachim, Revision 1, 2026-12-21 (Option A).
- **Nachkontrolle:** blockiert. Im Arbeitsbaum sind während des Laufs drei untracked Dateien eines anderen Vorgangs (`2026-12-21-skills-as-folders-mit-sekundaerquelle-aufnehmen`) entstanden; der Manifest-Vergleich erfasst sie als Abweichung. Der Inhalt dieses Falls entspricht dem Delta.

## 2026-12-21 — 2026-12-21-skills-as-folders-mit-sekundaerquelle-aufnehmen

- **Änderung:** Quellen `agentskills-spezifikation`, `agentskills-client-implementation`, `claude-code-skills`, `skills-as-folders` mit Rohauszügen; Claims `skills-als-ordner`, `skills-laden-stufen`, `skills-pfade`, `skills-zero-boilerplate`; Konzept 18 `skills-as-folders`; Navigationslinks in Konzept 09 und 16; vier Zeilen im Beziehungsregister; `_tools/index.py` um Konzept 18 ergänzt.
- **Prüfung:** `check.py` pass (79 Notizen, 0 Fehler); `links.py` 0 defekt. Nachkontrolle blockiert: Abschnittsnummer der Analyse stimmt nicht mit dem Delta-Abschnitt überein.
- **Abweichungen:** `skills-als-ordner` mit `beleglage: begrenzt` statt `mittel`; `_tools/index.py` außerhalb des Deltas geändert.
- **Freigabe:** Joachim, Revision 1, 2026-12-21.

## 2026-12-21 — 2026-12-21-nachkontrolle-mast-anhang-a-abschliessen

- **Änderung:** Verweis im Ergebnis des Ursprungsfalls `2026-12-21-mast-anhang-a-aus-v1-belegen` auf diesen Folgefall; Ergebnisbericht dieses Falls. Am Bestand keine Änderung.
- **Zweck:** Abschluss des Ursprungsfalls, dessen Nachkontrolle wegen fremder untracked Dateien blockiert war. Der Ursprungsfall bleibt `blockiert`.
- **Freigabe:** Joachim, Revision 1, 2026-12-21 (Option A).

## 2026-12-21 — 2026-12-21-manifest-scope-der-nachkontrolle-eingrenzen

- **Änderung:** Nachkontrolle erfasst fremde Änderungen im Arbeitsbaum nur noch als Hinweis. Die Stufe-02-Ausgabe listet ihre Dateien in `geaenderte_dateien`; das Manifest trägt ab jetzt `nachkontrolle_version: 2`. Umfang: `_tools/entscheidungen.py`, `pflege/CONTEXT.md` (Schritt 6), `_templates/pflege-ergebnis.md`.
- **Prüfung:** Probelauf in einer Kopie mit vier Fällen (gelistet mit Fremdem: umgesetzt; ungelistete Delta-Änderung, Listung außerhalb des Deltas, fehlendes Feld: blockiert), alle wie erwartet. `pruefen`: 15 konsistent.
- **Reichweite:** Gilt ab dem nächsten Start. Dieser Vorgang selbst prüft nach der alten Regel, weil er mit dem alten Startcode gestartet wurde.
- **Nachkontrolle:** blockiert. Nach der alten Regel meldete sie drei fremde untracked Dateien eines parallelen Vorgangs (`2026-12-21-skills-as-folders-korrektur-der-nachkontrolle`). Der Status bleibt `blockiert`.
- **Freigabe:** Joachim, Revision 1, 2026-12-21 (Option A).

## 2026-12-21 — 2026-12-21-skills-as-folders-korrektur-der-nachkontrolle

- **Änderung:** keine neuen Inhalte. Bestandsstand der Vorgänge `2026-12-21-skills-as-folders-als-methode-aufnehmen` und `2026-12-21-skills-as-folders-mit-sekundaerquelle-aufnehmen` als Delta dokumentiert (Abschnittsnummer, `_tools/index.py`, Beleglage `skills-als-ordner`).
- **Prüfung:** Vorhandensein und Inhalt der 13 Delta-Dateien geprüft; `check.py` pass (79 Notizen, 0 Fehler); `pruefen` konsistent (15).
- **Freigabe:** Joachim, Revision 1, 2026-12-21.
- **Nachkontrolle (Korrektur):** blockiert, weil das Feld `geaenderte_dateien` im 02-Output zunächst fehlte; nach der Ergänzung war der Vorgang bereits abgeschlossen. Ein erneuter Lauf ist nicht vorgesehen.

## 2026-12-21 — 2026-12-21-abschluss-manifest-scope-der-nachkontrolle

- **Änderung:** Verweis im Ergebnis des Ursprungsvorgangs `2026-12-21-manifest-scope-der-nachkontrolle-eingrenzen` auf diesen Folgefall; Ergebnisbericht dieses Falls. Am Werkzeug und am Bestand keine Änderung.
- **Zweck:** Abschluss des Ursprungsvorgangs, dessen Nachkontrolle nach der alten Regel blockiert war. Der Ursprungsvorgang bleibt `blockiert`.
- **Freigabe:** Joachim, Revision 1, 2026-12-21 (Option A).

## 2026-12-22 — 2026-12-22-icm-konformitaet-befunde-aus-dem-audit-beheben

- **Änderung:** Zahlen und Route in `CONTEXT.md` korrigiert; `check.py` erkennt veralteten Linkgraphen; Pilot-Übersicht zeigt den echten Fallstatus; Ordnerbeschreibungen, Check-Abschnitte, Leseregeln und begründete Abweichungen ergänzt.
- **Prüfung:** `check.py` vor Neubau `fail` (erwartet), danach `pass`; `pruefen` konsistent (17).
- **Freigabe:** Joachim, Revision 1, 2026-12-22 (Option A).

## 2026-12-22 — 2026-12-22-konzept-agenten-teams-und-uebergaben-aus-vorhand

- **Änderung:** Konzept 19 „Agenten-Teams und Übergaben“, Verweis in Konzept 15, vier Beziehungen, Route „Team einführen“, Sinngraph-Eintrag.
- **Prüfung:** Nachkontrolle mit `check.py` und `pruefen`.
- **Freigabe:** Joachim, Revision 1, 2026-12-22 (Option A).

## 2026-12-22 — 2026-12-22-baureihenfolge-und-vorlage-offener-freigaben

- **Änderung:** `index.py` läuft vor Linkgraph und Viewer; offene Freigaben sind in jedem Chat vorzulegen.
- **Prüfung:** Nachkontrolle mit `check.py` und `pruefen`.
- **Freigabe:** Joachim, Revision 1, 2026-12-22 (Option A).

## 2026-12-22 — 2026-12-22-beziehungen-der-produktabsicht-ergaenzen

- **Änderung:** Vier Beziehungen zur Produktabsicht (Register jetzt 66), Links auf die Konzepte 03, 05 und 10 in Konzept 01.
- **Prüfung:** `links.py` ohne kaputte Links, `pruefen` und `check.py` bestanden.
- **Freigabe:** johappel, Revision 2, 2026-12-22 (Option A).

## 2026-12-22 — 2026-12-22-luecken-mit-guards-injection-evals-mcp-review

Konzepte 20 (Prompt Injection) und 21 (Agenten-Evals) aufgenommen, 08 und 10 ergänzt, sechs Quellen, acht Claims, fünf Beziehungen. check.py: PASS.

## 2026-12-22 — 2026-12-22-ralph-grenze-mit-pflege-verbinden

- **Änderung:** Konzept 08 und 12 verweisen aufeinander; Grenze der Ralph-Schleife bei bestehendem Code in 12 benannt; Beziehung `ausfuehrbare-pruefungen | spannt | pflege-durch-reparatur` (Register jetzt 72 typisierte Beziehungen).
- **Prüfung:** `links.py` ohne kaputte Links, `pruefen` und `check.py` bestanden.
- **Freigabe:** johappel, Revision 1, 2026-12-22 (Option A).

## 2026-12-22 — 2026-12-22-konnektoren-rechte-und-datenklassen

- **Änderung:** Konzepte 22 (Konnektoren und Rechte) und 23 (Datenklassen), 04 und 16 ergänzt, drei Quellen, vier Claims, sechs Beziehungen (Register jetzt 78).
- **Prüfung:** `links.py` ohne kaputte Links, `pruefen` und `check.py` bestanden.
- **Freigabe:** johappel, Revision 1, 2026-12-22 (Option A).

## 2026-12-22 — 2026-12-22-erledigte-blockaden-aus-der-uebersicht-nehmen

- **Änderung:** Befehl `entscheidungen.py erledigt`; die Übersicht lässt markierte Blockadefälle aus. Sieben Fälle vom 2026-12-21 markiert.
- **Prüfung:** Probelauf in einer Kopie; Nachkontrolle mit `check.py` und `pruefen`.
- **Freigabe:** Joachim, Revision 1, 2026-12-22 (Option A).

## 2026-12-22 — 2026-12-22-dora-roi-bericht-2026-aufnehmen

- **Änderung:** Quelle DORA ROI 2026 mit Rohauszug, zwei Claims (J-Kurve, Beispielrechnung), ROI-Abschnitt in 13; PDF per `.gitignore` ausgeschlossen.
- **Prüfung:** `links.py`, `pruefen` und `check.py` bestanden.
- **Freigabe:** johappel, Revision 1, 2026-12-22 (Option A).
