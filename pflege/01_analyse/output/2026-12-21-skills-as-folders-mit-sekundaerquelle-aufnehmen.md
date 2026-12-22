---
type: pflege-analyse
id: 2026-12-21-skills-as-folders-mit-sekundaerquelle-aufnehmen
status: vorschlag
analysiert: 2026-12-21
auftrag: "../../anfragen/2026-12-21-skills-as-folders-mit-sekundaerquelle-aufnehmen.md"
---
# Pflegeanalyse: Skills-as-Folders mit Sekundärquelle aufnehmen

## 1. Einordnung

Neuaufnahme: eine neue Konzeptnotiz (18 Skills-as-Folders), vier neue Claims,
drei Primärquellen und eine Sekundärquelle. Der Vorgang setzt das Delta des
blockierten Vorgangs `2026-12-21-skills-as-folders-als-methode-aufnehmen` um.
Der einzige Unterschied: Der Claim `skills-zero-boilerplate` bekommt seine
Quelle, die Sekundärquelle des eingefügten Texts.

Der Vorgang `2026-12-21-skills-as-folders-als-methode-aufnehmen` bleibt
`blockiert` und wird nicht verändert.

## 2. Quellen

| Key | Typ | Herkunft | Rolle |
|---|---|---|---|
| `agentskills-spezifikation` | `anbieterdokumentation` | https://agentskills.io/specification | Primär: Pflichtfelder, Verzeichnisstruktur, Ladestufen. Kein Datum auf der Seite. |
| `agentskills-client-implementation` | `anbieterdokumentation` | https://agentskills.io/client-implementation/adding-skills-support | Primär: `.agents/skills/` als Konvention, Vorrang Projekt vor Benutzer. Kein Datum. |
| `claude-code-skills` | `anbieterdokumentation` | https://code.claude.com/docs/en/skills | Primär: Ladeorte von Claude Code. `.agents/` wird nicht genannt. Kein Datum; Abruf nach etwa 40.000 von 109.715 Zeichen abgeschnitten. |
| `skills-as-folders` | `erfahrungsbericht` | vom Nutzer eingefügter Text, Urheber unbekannt, kein Datum | Sekundär. Belegt nur, was der Text behauptet. |

Die Pfadangaben des zweiten eingefügten Texts zu OpenCode, Hermes und Codex
werden nicht übernommen; sie sind in den Primärquellen nicht bestätigt.

Lücke: Herausgeber und Datum der beiden agentskills-Seiten sind nicht
ausgewiesen. Die Quellennotizen markieren das.

## 3. Strukturelle Nachbarschaft (ICM-Linkgraph)

- [Konzept 16 ICM](../../../concepts/16_interpretable-context-methodology.md):
  erwähnt Skills nicht; „Verwandte Konzepte“ bekommen einen Navigationslink.
- [Konzept 09 Leitplanken](../../../concepts/09_deterministische-leitplanken.md):
  nennt „eine `CLAUDE.md` oder eine Skill“ als nicht erzwingende Form; bekommt
  einen Navigationslink.
- [Konzept 03 Kontext-Kuratierung](../../../concepts/03_kontext-kuratierung.md):
  Auswahl über die Beschreibung im Skill-Kopf; nur Verlinkung im Text der
  Konzeptnotiz 18, keine Änderung an 03.

## 4. Inhaltliche Nachbarschaft (kuratierte Sinnebene)

Im [Beziehungsregister](../../../_meta/beziehungen.md):

- `interpretable-context-methodology` (Zeilen 83–87, 93): ICM legt Reihenfolge,
  Übergaben und Prüfstellen in die Ordnerstruktur. Ein Skill legt nur eine
  Fähigkeit ab. Die Beziehung „spannt“ passt.
- `deterministische-leitplanken`: Die `SKILL.md` ist Anweisung, keine Sperre.
- `menschliche-verantwortung`: Skills, die Entwürfe für öffentliche Kanäle
  erzeugen, brauchen Freigabe vor Veröffentlichung.
- `kontext-kuratierung`: die Auswahl eines Skills über seine Beschreibung.

## 5. Vorgeschlagenes Delta

| Datei | Aktion | Inhalt / Bezug |
|---|---|---|
| `sources/agentskills-spezifikation.md` | neu | Quellennotiz nach Vorlage. Lücke: Datum. Grenzen: Standardtext, keine Scan-Pfade. |
| `sources/raw/agentskills-spezifikation.md` | neu | Wörtlicher, gekürzter Auszug: Pflichtfelder `name` und `description` mit Zeichengrenzen; Verzeichnisstruktur; Ladestufen. Aus dem Abruf in Stufe 02. |
| `sources/agentskills-client-implementation.md` | neu | Quellennotiz nach Vorlage. |
| `sources/raw/agentskills-client-implementation.md` | neu | Wörtlicher Auszug zu `.agents/skills/` und Vorrang. |
| `sources/claude-code-skills.md` | neu | Quellennotiz nach Vorlage. Grenze: Abruf abgeschnitten. |
| `sources/raw/claude-code-skills.md` | neu | Wörtlicher Auszug der Tabelle „Choose where skills load“ und des Satzes zum Laden. |
| `sources/skills-as-folders.md` | neu | Sekundärquelle nach Vorlage, `quelle_typ: erfahrungsbericht`, Urheber „unbekannt (vom Nutzer eingefügt)“. Lücke: Datum. |
| `sources/raw/skills-as-folders.md` | neu | Wörtlicher Auszug der zwei Sätze, die der Claim braucht: „Statt komplexen Code oder JSON-Pipelines zu bauen, kapselt man Marketing-Wissen heute in einfachen Markdown- und Skript-Ordnern“ und „Marketing-Leute können die „Skills“ ihres Agenten einfach bearbeiten, indem sie eine Textdatei (`.md`) umschreiben, statt ein Framework anzufassen.“ |
| `claims/skills-als-ordner.md` | neu | Pflichtdatei `SKILL.md`, Pflichtfelder `name` und `description`, optionale Verzeichnisse. Beleg: Spezifikation. `beleglage: mittel`. |
| `claims/skills-laden-stufen.md` | neu | Drei Ladestufen. Beleg: Spezifikation. `beleglage: begrenzt`. |
| `claims/skills-pfade.md` | neu | `.agents/skills/` als Konvention laut Client-Seite; Claude Code liest `.claude/skills/` und nennt `.agents/` nicht. Beleg: beide Seiten. `beleglage: begrenzt`. |
| `claims/skills-zero-boilerplate.md` | neu | Behauptung des Texts: Marketing-Leute bearbeiten Skills, indem sie eine Markdown-Datei umschreiben, ohne Framework. Quelle: `skills-as-folders`. Keine Messung. `beleglage: begrenzt`. |
| `concepts/18_skills-as-folders.md` | neu | Konzept nach Vorlage. Kernidee: wiederkehrende Fähigkeit als Ordner, bei Bedarf geladen, ohne festen Ablauf. Abgrenzung zu ICM. Pfadhinweis: `.agents/skills/` für Portabilität, `.claude/skills/` für Claude Code. `quellen: [agentskills-spezifikation, agentskills-client-implementation, claude-code-skills, skills-as-folders]`. `beleglage: begrenzt`. |
| `concepts/16_interpretable-context-methodology.md` | ändern (nur Navigation) | „Verwandte Konzepte“ um `18 Skills-as-Folders`. |
| `concepts/09_deterministische-leitplanken.md` | ändern (nur Navigation) | „Verwandte Konzepte“ um `18 Skills-as-Folders`. |
| `_meta/beziehungen.md` | ändern | Vier Zeilen, siehe Abschnitt 6. |
| `_index.md`, `_meta/graph.jsonl`, `_meta/viz.html`, `_meta/beziehungen.html`, `_meta/check.md`, `_meta/entscheidungen.md` | erzeugt | Über die Befehle der Stufe 02. |

Datumsangaben: Wo die Quelle kein Datum ausweist, steht im Feld `datum` die
Angabe `unbekannt`, sofern `check.py` das zulässt. Sonst wird der Abrufmonat
mit der Notiz „Datum = Abrufmonat“ gesetzt. Stufe 02 entscheidet das anhand
des Prüflaufs und meldet es im Ergebnis.

## 6. Beziehungsdelta

| Von | Typ | Nach | Warum |
|---|---|---|---|
| `interpretable-context-methodology` | spannt | `skills-as-folders` | ICM legt Reihenfolge, Übergaben und Prüfstellen in die Ordnerstruktur; ein Skill legt nur eine Fähigkeit ab. Abwägung, keine Ersetzung. |
| `skills-as-folders` | baut_auf | `kontext-kuratierung` | Ein Skill wird nur geladen, wenn seine Beschreibung zur Aufgabe passt. |
| `deterministische-leitplanken` | bedacht_in | `skills-as-folders` | Eine `SKILL.md` ist Anweisung und keine Sperre (Konzept 09). Skripte brauchen mechanische Grenzen. |
| `menschliche-verantwortung` | bedacht_in | `skills-as-folders` | Skills, die Entwürfe für öffentliche Kanäle erzeugen, brauchen Freigabe vor Veröffentlichung. |

## 7. Nicht ändern / offen

- **Nicht ändern:** keine Neustrukturierung; keine Übernahme der
  Marketing-Beispiele (`brand-voice`, `marketingskills`) als Belege; keine
  Aussage über messbaren Nutzen; die Nummern anderer Konzepte bleiben.
- **Offen 1:** Herausgeber und Datum der agentskills-Seiten.
- **Offen 2:** Weitere Werkzeuge (OpenCode, Hermes, Codex) als Quellen: eigener
  Vorgang, falls gewünscht.
- **Offen 3:** Navigationslink in Konzept 09: Vorschlag ja.

## 8. Aufwand und Risiko

- Umfang: vier Quellennotizen, vier Rohauszüge, vier Claims, eine Konzeptnotiz,
  zwei Navigationslinks, vier Beziehungszeilen, erzeugte Kataloge.
- Prüfrisiken: Rohauszüge müssen wörtlich sein und kurz bleiben; die
  Datumsfrage (oben); der Vergleich zum `.agents/skills`-Pfad ist als Vergleich
  zu kennzeichnen; die Zeile „spannt“ darf nicht als Kritik an ICM gelesen werden.
- Risiko gering: Bestehende Aussagen ändern sich nicht außer durch die
  Navigationslinks.

## Übergabe

Der Entscheidungsstand dieses Vorschlags steht im Entscheidungsblatt
`../../entscheidungen/2026-12-21-skills-as-folders-mit-sekundaerquelle-aufnehmen.md`.
Die Analyse ist die angebotene Fassung; ihre Freigabe wird nicht in diesem
Dokument eingetragen.
