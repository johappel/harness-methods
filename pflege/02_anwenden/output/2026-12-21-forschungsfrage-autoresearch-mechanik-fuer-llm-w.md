---
type: pflege-ergebnis
id: 2026-12-21-forschungsfrage-autoresearch-mechanik-fuer-llm-w
status: umgesetzt
abgeschlossen: 2026-12-21
analyse: "../../01_analyse/output/2026-12-21-forschungsfrage-autoresearch-mechanik-fuer-llm-w.md"
---
# Pflegeergebnis: Forschungsfrage: Autoresearch-Mechanik für LLM-Wiki

## Umsetzung

Freigabe: Joachim, 2026-12-21, Revision 1 (Entscheidungsblatt
`../../entscheidungen/2026-12-21-forschungsfrage-autoresearch-mechanik-fuer-llm-w.md`).
Umgesetzt wurde das freigegebene Delta: eine Quelle, zwei Claims und ein Absatz in
Konzept 08. Keine Änderung an Konzept 17, an Routen, am Beziehungsregister oder an
`CONTEXT.md`.

## Geänderte Dateien

- `sources/autoresearch.md` – neu, Quellennotiz
- `sources/raw/autoresearch.md` – neu, Rohauszüge aus README und `program.md`
- `claims/autoresearch-mechanik.md` – neu, Claim zur Messwert-Schleife
- `claims/autoresearch-kein-llm-wiki-bezug.md` – neu, Claim zum Nullbefund im Textbestand
- `concepts/08_ausfuehrbare-pruefungen.md` – Absatz in „Wo es endet“, zwei Verweise
  in „Belege und Verbindungen“
- Generierte Dateien neu gebaut: `sources/_index.md`, `claims/_index.md`,
  `concepts/_index.md`, `_meta/graph.jsonl`, `_meta/viz.html`,
  `_meta/beziehungen.html`, `_meta/beziehungen.svg`, `_meta/entscheidungen.md`,
  `_meta/check.md`
- `pflege/entscheidungen/…` (Status `umgesetzt` über `abschluss`)
- `log.md` – Eintrag

## Ausgeführte Prüfungen

- `python -I _tools/links.py … --graph _meta/graph.jsonl` – 430 Links und
  Eingaben geprüft, **3 defekte Verweise** in `_pilot/…` (Dateien
  `_pilot/Auftraege/20261220-llm-wiki-abgleich/02_bearbeiten/CONTEXT.md` und
  `_pilot/Auftraege/_vorlage/02_bearbeiten/CONTEXT.md`, Eingaben
  `01_verstehen/check.md` beziehungsweise `01_verstehen/output/verstaendnis.md`).
  Die Verweise liegen außerhalb der geänderten Dateien; sie waren vor diesem Lauf
  bereits vorhanden und sind nicht behoben.
- `python -I _tools/viz.py _meta/graph.jsonl -o _meta/viz.html` – 35 Knoten, 101 Kanten
- `python -I _tools/index.py` – Kataloge neu geschrieben
- `python -I _tools/entscheidungen.py pruefen` – PASS, 4 Entscheidungen konsistent
- `python -I _tools/check.py` – PASS: 53 Notizen, 57 Blockzitate, 48 Beziehungen,
  16 Konzeptknoten, 0 Fehler

## Abweichungen und offene Punkte

- **Quelle-Typ:** Die Analyse schlug `quelle_typ: Code-Repository` vor. Das Schema
  kennt diesen Typ nicht; verwendet wurde `anbieterdokumentation` mit Hinweis in der
  Quellennotiz.
- **Ein Rohauszug statt zwei:** Die Analyse nannte `sources/raw/autoresearch-readme.md`
  und `sources/raw/autoresearch-program.md`. Der Prüfer (`check.py`) erwartet je Quelle
  eine Datei `raw/<key>.md`. Beide Auszüge stehen deshalb in
  `sources/raw/autoresearch.md`, mit Anker je Abschnitt. Inhalt und Umfang sind unverändert.
- **Idea File nicht als Rohauszug:** Der Nullbefund zu `llm-wiki` (kein Bezug zu
  autoresearch) ist im Claim `autoresearch-kein-llm-wiki-bezug` nur als Prüfstand
  benannt. Ein Rohauszug des Gists liegt im Bundle nicht vor und wurde nicht ergänzt.
- **Nachkontrolle ausstehend:** Der Vergleich des Diffs mit der freigegebenen Analyse
  durch einen Menschen oder einen getrennten Prüf-Agenten ist noch nicht erfolgt.
- Die Frage, ob `program.md`-„NEVER STOP“ mit `menschliche-verantwortung` und
  `autonomiestufen` im Beziehungsregister eine eigene Zeile braucht, bleibt offen; die
  Analyse schlug keine vor.
