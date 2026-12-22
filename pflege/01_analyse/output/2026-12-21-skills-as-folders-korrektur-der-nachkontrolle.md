---
type: pflege-analyse
id: 2026-12-21-skills-as-folders-korrektur-der-nachkontrolle
status: vorschlag
analysiert: 2026-12-21
auftrag: "../../anfragen/2026-12-21-skills-as-folders-korrektur-der-nachkontrolle.md"
---
# Pflegeanalyse: Skills-as-Folders Korrektur der Nachkontrolle

## 1. Einordnung

Korrektur des blockierten Vorgangs `2026-12-21-skills-as-folders-mit-sekundaerquelle-aufnehmen`.
Die Inhalte dieses Vorgangs stehen bereits im Bestand und sind geprüft
(`check.py` pass, `pruefen` konsistent). Blockiert hat die Nachkontrolle, weil
das Delta nicht dort stand, wo sie es liest, und weil zwei Abweichungen nicht
dokumentiert waren.

Dieser Vorgang dokumentiert den vorhandenen Bestandsstand als Delta neu. Er legt
keinen Inhalt neu an. Stufe 02 prüft nur, ob der Bestand dem Delta entspricht,
und führt die Prüfungen aus. Weicht ein Dateiinhalt ab, stoppt Stufe 02.

Abweichungen gegenüber dem blockierten Vorgang, jetzt ausdrücklich im Delta:

- `_tools/index.py`: Beschriftung und Position für Konzept `skills-as-folders`.
- `claims/skills-als-ordner.md`: `beleglage: begrenzt` (nicht `mittel`), weil ein
  einzelner Standardtext die Schemastufe `mittel` nicht erfüllt.
- Quellen `agentskills-spezifikation`, `agentskills-client-implementation`,
  `claude-code-skills`: `status: geprueft` nach Abgleich mit einem zweiten Abruf,
  nicht mit dem HTML-Quelltext. Datum `unbekannt`.

## 2. Strukturelle Nachbarschaft (ICM-Linkgraph)

- Konzept 16 und 09 erhalten je einen Navigationslink auf Konzept 18.
- Konzept 18 verlinkt Quellen und Claims; der Graph ist nach `links.py` vollständig (0 defekt).
- Der Visualisierungsgenerator kennt Konzept 18 jetzt über `_tools/index.py`.

## 3. Inhaltliche Nachbarschaft (kuratierte Sinnebene)

Im [Beziehungsregister](../../../_meta/beziehungen.md) vier Zeilen zu
`skills-as-folders`: `interpretable-context-methodology` spannt,
`skills-as-folders` baut auf `kontext-kuratierung`, `deterministische-leitplanken`
und `menschliche-verantwortung` bedacht in `skills-as-folders`.

## 4. Vorgeschlagenes Delta

| Datei | Aktion | Inhalt / Bezug |
|---|---|---|
| `sources/agentskills-spezifikation.md` | neu | Primärquelle; `geprueft` nach zweitem Abruf; Datum unbekannt. |
| `sources/raw/agentskills-spezifikation.md` | neu | Rohauszug: Pflichtfelder, Verzeichnisstruktur, Ladestufen. |
| `sources/agentskills-client-implementation.md` | neu | Primärquelle; `geprueft` nach zweitem Abruf; Datum unbekannt. |
| `sources/raw/agentskills-client-implementation.md` | neu | Rohauszug: Verzeichnisse und Vorrang. |
| `sources/claude-code-skills.md` | neu | Primärquelle; `geprueft` nach zweitem Abruf, nur für den gelesenen Teil. |
| `sources/raw/claude-code-skills.md` | neu | Rohauszug: Ladeorte-Tabelle und Auslösesatz. |
| `sources/skills-as-folders.md` | neu | Sekundärquelle des eingefügten Texts; Urheber unbekannt; `geprueft` gegen den Chat-Wortlaut. |
| `sources/raw/skills-as-folders.md` | neu | Rohauszug: zwei Sätze aus dem eingefügten Text. |
| `claims/skills-als-ordner.md` | neu | Claim; `beleglage: begrenzt`. |
| `claims/skills-laden-stufen.md` | neu | Claim; `beleglage: begrenzt`. |
| `claims/skills-pfade.md` | neu | Claim; `beleglage: begrenzt`. |
| `claims/skills-zero-boilerplate.md` | neu | Claim; Quelle `skills-as-folders`; `beleglage: begrenzt`. |
| `concepts/18_skills-as-folders.md` | neu | Konzept 18 nach Vorlage; Quellen und Claims verlinkt. |
| `concepts/09_deterministische-leitplanken.md` | ändern | Navigationslink `18 Skills-as-Folders` in „Verwandte Konzepte“. |
| `concepts/16_interpretable-context-methodology.md` | ändern | Navigationslink `18 Skills-as-Folders` in „Verwandte Konzepte“. |
| `_meta/beziehungen.md` | ändern | Vier Zeilen zu `skills-as-folders`. |
| `_tools/index.py` | ändern | Beschriftung und Position für `skills-as-folders` in den Tabellen `NODE_LABELS` und `NODE_CENTERS`. |

Erzeugt, nicht von Hand: `_index.md` in `sources`, `claims`, `concepts`;
`_meta/graph.jsonl`, `_meta/viz.html`, `_meta/beziehungen.html`, `_meta/beziehungen.svg`,
`_meta/check.md`, `_meta/entscheidungen.md`.

## 5. Beziehungsdelta

| Von | Typ | Nach | Warum |
|---|---|---|---|
| `interpretable-context-methodology` | spannt | `skills-as-folders` | ICM legt Reihenfolge, Übergaben und Prüfstellen in die Ordnerstruktur; ein Skill legt nur eine Fähigkeit ab. Abwägung, keine Ersetzung. |
| `skills-as-folders` | baut_auf | `kontext-kuratierung` | Ein Skill wird nur geladen, wenn seine Beschreibung zur Aufgabe passt. |
| `deterministische-leitplanken` | bedacht_in | `skills-as-folders` | Eine `SKILL.md` ist Anweisung und keine Sperre. |
| `menschliche-verantwortung` | bedacht_in | `skills-as-folders` | Skills, die Entwürfe für öffentliche Kanäle erzeugen, brauchen Freigabe vor Veröffentlichung. |

## 6. Nicht ändern / offen

- **Nicht ändern:** Inhalte von Quellen, Claims und Konzept 18; die Marketing-Beispiele
  bleiben aus den Belegen heraus; keine Aussage über messbaren Nutzen.
- **Offen 1:** Herausgeber und Datum der agentskills-Seiten und der Claude-Code-Seite.
- **Offen 2:** Der HTML-Quelltext der Primärquellen ist nicht geprüft; nur ein zweiter Abruf.
- **Offen 3:** Ob weitere Werkzeuge als Quellen aufgenommen werden; eigener Vorgang.

## 7. Aufwand und Risiko

- Umfang: Dokumentation des bereits vorhandenen Bestands; Stufe 02 prüft, ändert nichts Neues.
- Risiko: Stufe 02 muss die Dateiinhalte gegen das Delta prüfen. Weichen sie ab,
  stoppt sie; das wäre dann ein Befund, kein Anlass zum Umschreiben.

## Übergabe

Der Entscheidungsstand steht im Entscheidungsblatt
`../../entscheidungen/2026-12-21-skills-as-folders-korrektur-der-nachkontrolle.md`.
Die Analyse ist die angebotene Fassung; ihre Freigabe wird nicht in diesem
Dokument eingetragen.
