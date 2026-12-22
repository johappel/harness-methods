---
type: pflege-analyse
id: 2026-12-21-skills-as-folders-als-methode-aufnehmen
status: vorschlag
analysiert: 2026-12-21
revision_des_vorschlags: 2
auftrag: "../../anfragen/2026-12-21-skills-as-folders-als-methode-aufnehmen.md"
---
# Pflegeanalyse: Skills-as-Folders als Methode aufnehmen

## 1. Einordnung

Neuaufnahme: eine **neue Quelle** und ein **neues Konzept**. Das Konzept ist
gerechtfertigt, weil Skills-as-Folders ein eigenständiges Muster trägt: eine
wiederkehrende Fähigkeit liegt als Ordner vor und wird bei Bedarf geladen, ohne
Einbindung in einen Ablauf. Die nächstliegenden Konzepte (16 ICM, 09
Leitplanken, 03 Kontext-Kuratierung) werden berührt, nicht ersetzt.

**Revision 2 gegenüber Revision 1:** Der Nutzer hat die Spezifikation als
zentrale Quelle benannt. Die Primärquellen wurden in dieser Stufe abgerufen
(Lesestand 2026-12-21; keine der Seiten nennt ein Datum). Der eingefügte Text
bleibt eine Sekundärquelle mit unbekanntem Urheber. Seine Pfadangaben zu
einzelnen Werkzeugen (OpenCode, Hermes, Codex) sind in den Primärquellen nicht
bestätigt und werden nicht übernommen.

## 2. Primärquellen: was sie belegen

Diese Angaben stammen aus Zusammenfassungen der abgerufenen Seiten. Wörtliche
Rohauszüge entstehen in Stufe 02 aus dem erneut abgerufenen Originaltext.

**[Spezifikation](https://agentskills.io/specification)**

- Pflichtdatei `SKILL.md` mit YAML-Frontmatter; Pflichtfelder `name` (1–64
  Zeichen, Kleinbuchstaben, Ziffern, Bindestriche; muss dem Verzeichnisnamen
  entsprechen) und `description` (1–1024 Zeichen).
- Optionale Verzeichnisse `scripts/`, `references/`, `assets/`.
- Laden in drei Stufen (progressive disclosure): Name und Beschreibung beim
  Start; der Body bei Aktivierung; Dateien bei Bedarf.
- Die Spezifikation schreibt keinen Scan-Pfad vor.

**[Client-Implementierung](https://agentskills.io/client-implementation/adding-skills-support)**

- Empfohlen werden je Geltungsbereich zwei Pfade: der native Ordner des Clients
  (`.<client>/skills/`) und `.agents/skills/` als clientübergreifende Konvention.
- Projektebene überschreibt Benutzerebene; bei Namenskollision soll gewarnt
  werden.

**[Claude Code: Skills](https://code.claude.com/docs/en/skills)**

- Gelesen werden `.claude/skills/` (projekt- und benutzerbezogen), verschachtelte
  Unterordner, Plugin-Skills und `--add-dir`-Verzeichnisse.
- `.agents/skills/` wird auf der Seite nicht erwähnt.
- Laden: automatisch bei passender Beschreibung oder manuell über `/name`.

Folgerung für den Pfad: Ein Skill unter `.agents/skills/` ist portabel. Claude
Code liest laut seiner Dokumentation aber nur `.claude/skills/`. Wer beides will,
braucht einen Link oder eine Kopie. Diese Folgerung kommt aus dem Vergleich der
Seiten und ist kein Befund eines Tests.

## 3. Strukturelle Nachbarschaft (ICM-Linkgraph)

Der Linkgraph kennt die neue Notiz erst nach der Anwendung. Heute betroffen
sind über Links:

- [Konzept 16 ICM](../../../concepts/16_interpretable-context-methodology.md):
  erwähnt Skills nicht; „Verwandte Konzepte“ sind reine Navigation.
- [Konzept 09 Leitplanken](../../../concepts/09_deterministische-leitplanken.md):
  nennt „eine `CLAUDE.md` oder eine Skill“ als nicht erzwingende Form. Die
  Verlinkung ist sinnvoll, in dieser Stufe nicht zu ändern.
- [Konzept 03 Kontext-Kuratierung](../../../concepts/03_kontext-kuratierung.md):
  Auswahl relevanten Kontexts, hier über die Beschreibung im Skill-Kopf.

Navigationslinks, die nach Anwendung gesetzt werden: aus Konzept 16 und 09 auf
das neue Konzept („Verwandte Konzepte“).

## 4. Inhaltliche Nachbarschaft (kuratierte Sinnebene)

Im [Beziehungsregister](../../../_meta/beziehungen.md) betroffen:

- `interpretable-context-methodology` (Zeilen 83–87, 93): ICM legt Reihenfolge,
  Übergaben und Prüfstellen in die Ordnerstruktur. Das ist der eigentliche
  Unterschied zu Skills. Die Beziehung „spannt“ passt auch hier.
- `deterministische-leitplanken`: Die `SKILL.md` ist Anweisung, keine Sperre.
  Skripte in einem Skill brauchen mechanische Grenzen.
- `menschliche-verantwortung`: Skills, die Entwürfe für öffentliche Kanäle
  erzeugen, brauchen Freigabe vor Veröffentlichung.
- `kontext-kuratierung`: die Auswahl eines Skills über seine Beschreibung ist
  eine Form der Kuratierung.

Gegenrichtung: Keine bestehende Zeile hat Skills als Von- oder Nach-Knoten.

## 5. Vorgeschlagenes Delta

| Datei | Aktion | Inhalt / Bezug |
|---|---|---|
| `sources/agentskills-spezifikation.md` | neu | Primärquelle. `quelle_typ: anbieterdokumentation`. Urheber laut Seite prüfen, Datum: Monat unbekannt (Lücke). Abgerufen 2026-12-21. Grenzen: Standardtext, sagt nichts über Scan-Pfade einzelner Clients. |
| `sources/raw/agentskills-spezifikation.md` | neu | Wörtlicher, gekürzter Auszug des Abschnitts zu den Frontmatter-Feldern und zur Verzeichnisstruktur, in Stufe 02 aus dem neu abgerufenen Originaltext. Nur die für die Claims nötigen Stellen. |
| `sources/agentskills-client-implementation.md` | neu | Primärquelle zu Scan-Pfaden und Namenskollisionen. Rohauszug in Stufe 02. |
| `sources/raw/agentskills-client-implementation.md` | neu | Wörtlicher Auszug zu `.agents/skills/` und Namenskollision. |
| `sources/claude-code-skills.md` und `sources/raw/claude-code-skills.md` | neu | Primärquelle zu den Claude-Code-Pfaden. Die Notiz `claude-code.md` deckt Skills nicht ab; deshalb eine eigene Quelle. Rohauszug zur Pfadtabelle. |
| `sources/skills-as-folders.md` (eingefügter Text) | nicht anlegen | Nur Sekundärquelle mit unbekanntem Urheber. Wird nicht als Beleg geführt. Der Nutzer hat ihn im Chat eingefügt; die Analyse bleibt darauf ohne Beleg. |
| `claims/skills-als-ordner.md` | neu | Pflichtdatei `SKILL.md`, optionale Verzeichnisse, Frontmatter-Pflichtfelder. Beleg: Spezifikation. `beleglage: mittel` (ein Standardtext, kein unabhängiger Vergleich). |
| `claims/skills-laden-stufen.md` | neu | Drei Ladestufen (progressive disclosure). Beleg: Spezifikation. `beleglage: begrenzt` (Anbieter- bzw. Standardtext, keine Messung). |
| `claims/skills-pfade.md` | neu | `.agents/skills/` als clientübergreifende Konvention laut Client-Guide; Claude Code liest `.claude/skills/` und nennt `.agents/` nicht. Beleg: beide Seiten. `beleglage: begrenzt`. |
| `claims/skills-zero-boilerplate.md` | neu | Behauptung des eingefügten Texts, dass Fachleute Skills ohne Framework bearbeiten können. Als Behauptung formuliert, keine Messung. `beleglage: begrenzt`. Kein Beleg aus der Spezifikation. |
| `concepts/18_skills-as-folders.md` | neu | Konzept nach Vorlage, nächste freie Nummer 18. Kernidee: wiederkehrende Fähigkeit als Ordner, bei Bedarf geladen, ohne festen Ablauf. Abgrenzung zu ICM. Pfadhinweis: portabel über `.agents/skills/`, Claude Code über `.claude/skills/`. |
| `concepts/16_interpretable-context-methodology.md` | ändern (nur Navigation) | „Verwandte Konzepte“ um `18 Skills-as-Folders`. |
| `concepts/09_deterministische-leitplanken.md` | ändern (nur Navigation) | „Verwandte Konzepte“ um `18 Skills-as-Folders`. |
| `_meta/beziehungen.md` | ändern | Vier Zeilen, siehe Abschnitt 6. |
| `_index.md`, `_meta/graph.jsonl`, `_meta/viz.html`, `_meta/beziehungen.html` | erzeugt | Über `python -I _tools/index.py`. |

Frontmatter der neuen Konzeptnotiz (Vorschlag): `id: skills-as-folders`,
`cluster: arbeitsweise`, `reife: aufkommend`, `beleglage: begrenzt`,
`status: aktuell`, `quellen: [agentskills-spezifikation, agentskills-client-implementation, claude-code-skills]`.

Quellenhinweis: Die Konzeptnotiz nennt die Quellen nur mit dem Stand des
Abrufs. Die Claims belegen die Aussagen; das Konzept behauptet keine
Verbreitung, keinen Nutzen und keinen Vergleich mit ICM-Ergebnissen.

## 6. Beziehungsdelta

| Von | Typ | Nach | Warum |
|---|---|---|---|
| `interpretable-context-methodology` | spannt | `skills-as-folders` | ICM legt Reihenfolge, Übergaben und Prüfstellen in die Ordnerstruktur; ein Skill legt nur eine Fähigkeit ab. Für Abläufe mit Freigaben braucht es Stufen, für wiederkehrende Einzelfähigkeiten sind Skills passender. Abwägung, keine Ersetzung. |
| `skills-as-folders` | baut_auf | `kontext-kuratierung` | Ein Skill wird nur geladen, wenn seine Beschreibung zur Aufgabe passt. Die Auswahl hängt an der Kuratierung der Beschreibung. |
| `deterministische-leitplanken` | bedacht_in | `skills-as-folders` | Eine `SKILL.md` ist Anweisung und keine Sperre (Konzept 09). Skripte im Skill brauchen mechanische Grenzen. |
| `menschliche-verantwortung` | bedacht_in | `skills-as-folders` | Skills, die Entwürfe für öffentliche Kanäle erzeugen, brauchen Freigabe vor Veröffentlichung. |

## 7. Nicht ändern / offen

- **Nicht ändern:** Keine Neustrukturierung bestehender Konzepte; keine
  Übernahme der Marketing-Beispiele (`brand-voice`, `marketingskills`) als
  Belege; keine Aussage über messbaren Nutzen; die Nummern anderer Konzepte
  bleiben. Die Pfadangaben aus dem eingefügten Sekundärtext zu OpenCode, Hermes
  und Codex bleiben draußen, bis dafür Primärquellen abgerufen sind.
- **Offen 1:** Herausgeber und Datum der Spezifikation und der Client-Seite.
  Die Seiten nennen kein Datum; die Quellennotiz markiert das als Lücke.
- **Offen 2:** Ob weitere Werkzeuge (OpenCode, Hermes, Codex) als Quellen
  aufgenommen werden sollen. Das wäre ein eigener Pflegefall.
- **Offen 3:** Ob Konzept 09 einen Navigationslink bekommt. Vorschlag ja, weil
  es Skills schon nennt.

## 8. Aufwand und Risiko

- Umfang: drei Quellennotizen mit Rohauszügen, vier Claims, eine
  Konzeptnotiz, zwei Navigationslinks, vier Beziehungszeilen, erzeugte
  Kataloge.
- Leserouten: Konzept 16 und 09 bekommen einen Navigationslink. Die Routen
  „Neu bauen“ und „Pflegen“ bleiben unverändert.
- Prüfrisiken: Rohauszüge müssen wörtlich aus dem Originaltext stammen und
  kurz bleiben; Datumsangaben fehlen auf den Seiten; die Folgerung zum
  `.agents/skills`-Pfad muss als Vergleich gekennzeichnet bleiben; die
  Beziehungszeile „spannt“ darf nicht als Kritik an ICM gelesen werden.
- Risiko gering: Bestehende Aussagen ändern sich nicht, außer durch die
  Navigationslinks.

## Übergabe

Der aktuelle Entscheidungsstand dieses Vorschlags steht im Entscheidungsblatt
`../../entscheidungen/2026-12-21-skills-as-folders-als-methode-aufnehmen.md`.
Die Analyse ist die angebotene Fassung; ihre Freigabe wird nicht mehr in
diesem Dokument eingetragen.
