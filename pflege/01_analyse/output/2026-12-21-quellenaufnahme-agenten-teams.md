---
type: pflege-analyse
id: 2026-12-21-quellenaufnahme-agenten-teams
status: vorschlag
analysiert: 2026-12-21
auftrag: "../../anfragen/2026-12-21-quellenaufnahme-agenten-teams.md"
---
# Pflegeanalyse: Quellenaufnahme Agenten-Teams

## 1. Einordnung

**Quellenaufnahme ohne Konzept in diesem Lauf.** Der Auftrag verlangt vier
Kandidaten. Die Volltexte liegen vor (arXiv-HTML bzw. Anbieterdokumentation),
die Belege wurden über Subagenten als wörtliche Auszüge eingesammelt. Der
Auftrag nennt keine Claims; sie folgen aus den Auszügen und sind hier als
Vorschlag beschrieben.

Die Quellen sind unterschiedlich stark:

- **Zwei arXiv-Preprints** (MSEval, MAST) mit Methodik, aber ohne unabhängiges
  Peer-Review im Sinne des Schemas. `beleglage: begrenzt`.
- **Zwei Anbieterdokumentationen** (Claude Code Agent Teams, OpenAI Agents SDK)
  mit Funktions- und Grenzbeschreibungen, keine Wirksamkeitsbelege.
  `beleglage: begrenzt`.

Die Quellen belegen, dass Peer-Koordination existiert und Grenzen hat. Sie
belegen nicht, dass Teams bessere Ergebnisse liefern.

## 2. Strukturelle Nachbarschaft (ICM-Linkgraph)

- Die vier Quellen haben im Bestand noch keine Verknüpfung. Neue Notizen
  verlinken auf ihre Rohauszüge und auf die Claims.
- Die Claims verlinken auf je eine Quelle. Keine Claim-Notiz verlinkt auf
  Konzepte, damit sie nicht zufällig als Beleg für 14 oder 15 gelesen werden.
- Konzept 14 und 15 bleiben unberührt. Die Anbindung an sie folgt erst in
  einem späteren Konzept-Lauf.

## 3. Inhaltliche Nachbarschaft (kuratierte Sinnebene)

Keine Zeile in `_meta/beziehungen.md` ist betroffen. Die Quellen sind keine
Konzepte, daher entstehen hier keine typisierten Beziehungen.

Auswirkung auf den Vorgänger: Der Pflegefall
[Agenten-Teams und Übergaben](../../anfragen/2026-12-21-agenten-teams-und-uebergaben.md)
hat in Revision 1 einen Absatz vorgeschlagen, der die fehlende Quelle
beschreibt. Mit dieser Quellenaufnahme wäre der Absatz veraltet. Die Freigabe
dieses Vorgängers sollte deshalb nicht umgesetzt werden; siehe Abschnitt 6.

## 4. Vorgeschlagenes Delta

| Datei | Aktion | Inhalt / Bezug |
|---|---|---|
| `sources/raw/mseval-coordination-mode.md` | neu | Wörtlicher Auszug aus arXiv 2607.27877 (v1, 30.07.2026): Forschungsfrage, Definition der Topologien, Abstract-Sätze zur Streuung und Aufsicht, Limitations-Sätze. Nur Passagen mit Zitatbeleg. |
| `sources/mseval-coordination-mode.md` | neu | Quellennotiz nach Vorlage: Typ Preprint, Autoren Ren, Bai, Wang, Chen, Li (Tsinghua / Zhongguancun), Abruf 2026-12-21. Grenzen: Laufzahl widersprüchlich (Abstract 100, Ergebnisteil 300); Aufsichtsaussage im Widerspruch zu Anhang-Tabelle; Benchmark auf Web-Apps und Uni-Capstone-Projekte begrenzt. |
| `sources/raw/mast-fehlertaxonomie.md` | neu | Wörtlicher Auszug aus arXiv 2503.13657v3 (26.10.2025): Abstract-Satz zu κ = 0,88, Abschnitt 3.2, Abschnitt 4 zu „fundamental limitations“, Abschnitt 5.3 zu Systemdesign. |
| `sources/mast-fehlertaxonomie.md` | neu | Quellennotiz: Typ Preprint, Autoren Cemri, Pan u. a. (UC Berkeley); Grenzen: Der Annotator ist ein LLM-Judge (κ 0,77 gegen menschliche Labels); die Taxonomie erhebt keinen Vollständigkeitsanspruch. |
| `sources/raw/claude-code-agent-teams.md` | neu | Wörtlicher Auszug aus code.claude.com/docs/en/agent-teams (Abruf 2026-12-21, kein Datum auf der Seite): Definition, „experimental and disabled by default“, Self-claim, Teammate-Nachrichten, Limitations-Überschrift, Vergleich mit Subagenten, Kostenhinweis. |
| `sources/claude-code-agent-teams.md` | neu | Quellennotiz: Typ Anbieterdokumentation; Versionshinweis v2.1.317 auf Feature-Ebene; Grenzen: beschreibt die Funktion, nicht ihren Nutzen. |
| `sources/raw/openai-agents-handoffs.md` | neu | Wörtlicher Auszug aus openai.github.io/openai-agents-python/handoffs/ (Abruf 2026-12-21, kein Datum, keine SDK-Version): Definition, Verlauf standardmäßig vollständig, `input_filter`, Empfehlung zu Prompt-Hinweisen, „Handoffs stay within a single run.“ |
| `sources/openai-agents-handoffs.md` | neu | Quellennotiz: Typ Anbieterdokumentation; Grenzen: Die Zitate sind teils gekürzt (max. 125 Zeichen je Auszug); Nested-History nur als Beta. |
| `claims/mseval-topologie-streuung.md` | neu | Behauptung: Laut MSEval verschiebt die Wahl der Koordinationstopologie bei gleichen Modellen und Aufgaben die Scores um über 30 Punkte und verdoppelt die Laufzeit. Beleg: Abstract, wörtlich. `beleglage: begrenzt`. |
| `claims/mast-fehlermodi.md` | neu | Behauptung: MAST beschreibt 14 Fehlermodi in drei Kategorien. Beleg: Anhang A und Abschnitt 4. Kappa 0,88 bezieht sich auf die menschlichen Annotationsrunden, nicht auf den LLM-Annotator. |
| `claims/mast-systemdesign.md` | neu | Behauptung: Die Autoren führen viele Fehler auf Systemdesign und Agentenkoordination zurück, räumen aber fundamentale LLM-Grenzen ein. Formulierung ausdrücklich abgeschwächt. |
| `claims/claude-code-teams-experimentell.md` | neu | Behauptung: Anthropic bezeichnet Agent Teams in Claude Code als experimentell und standardmäßig deaktiviert; der Lead ist für die Sitzung fest, Teammates dürfen keine weiteren Teams starten. |
| `claims/claude-code-teams-aufwand.md` | neu | Behauptung: Anthropic schreibt, Agent Teams erzeugen Koordinationsaufwand und verbrauchen deutlich mehr Tokens als eine einzelne Sitzung. |
| `claims/handoff-verlauf.md` | neu | Behauptung: Im OpenAI Agents SDK erhält der übernehmende Agent standardmäßig die volle Gesprächshistorie; ein `input_filter` kann sie verändern; Handoffs gelten innerhalb eines Laufs. |
| generierte Dateien | neu gebaut | `_meta/entscheidungen.md`, `sources/_index.md`, `claims/_index.md`, `_meta/graph.jsonl`, `_meta/viz.html`, `_meta/check.md` über `_tools/index.py` und `check.py`; nicht von Hand. |
| `pflege/02_anwenden/output/2026-12-21-quellenaufnahme-agenten-teams.md` | neu | Ergebnisbericht nach Vorlage. |
| `log.md` | ändern | Eintrag für 2026-12-21 anhängen. |

Nicht im Delta: ein Claim zur Aufsichtsaussage aus MSEval (Widerspruch offen,
siehe Abschnitt 6); ChatDev, CrewAI, AutoGen, A2A, Drittanbieter-Guides und
das academia.edu-Dokument (nicht gewählt, siehe Auftrag).

### Wörtlich zu prüfende Passagen

Die Auszüge stammen aus den Subagenten-Berichten. Vor der Umsetzung muss jeder
Satz gegen den Volltext geprüft werden, weil die Berichte gekürzt oder mit
Zeichenbegrenzung gearbeitet haben. Besonders heikel:

- MSEval, Abstract: „For identical tasks and models, varying the topology shifts scores by over 30 points and doubles wall-clock time.“
- MAST, Abschnitt 3.2: „We measure agreement using Cohen's Kappa score, achieving a strong average of κ=0.88 in the final rounds.“
- Claude Code, Callout unter dem Seitentitel: „Agent teams are experimental and disabled by default.“
- OpenAI, Abschnitt Input filters: „Handoffs stay within a single run.“

## 5. Beziehungsdelta

Keine. Keine Konzepte betroffen, keine Zeile im Register geändert.

## 6. Nicht ändern / offen

- **Aufsichtsaussage in MSEval nicht übernehmen.** Der Abstract sagt, starke
  managerielle Aufsicht verschlechtert die Leistung. Der Anhang (Tabelle 8)
  gibt für die Aufsichtsvariante einen Mittelwert von 81,6 an, über dem
  Gesamtmittel von 80,1. Das ist nicht aufgelöst. Die Frage kann nur der
  Mensch oder der Prüf-Agent über den Volltext entscheiden.
- **Laufzahl in MSEval offen:** Abstract 100 Läufe, Ergebnisteil 300 Läufe
  (3 Modelle × 10 Projekte × 10 Modi). Die Quellennotiz nennt beide Zahlen; ein
  Claim mit Laufzahl wird nicht angelegt.
- **Datenfehler im MSEval-Text:** Die Spanne für P05 wird im Text mit
  58,7–96,2 angegeben; Tabelle 8 nennt 81,5–96,2. Nicht übernommen.
- **Vorgänger-Fall:** Die Revision 1 von
  [Agenten-Teams und Übergaben](../../entscheidungen/2026-12-21-agenten-teams-und-uebergaben.md)
  beschreibt eine Lücke. Mit dieser Quellenaufnahme ist sie überholt. Ihre
  Freigabe sollte nicht umgesetzt werden; ob sie abgelehnt oder durch eine
  Revision 2 ersetzt wird, entscheidet der Mensch.
- **Injektionsversuch im Abruf:** Die Doku-Seite von Claude Code enthielt im
  Vorspann eine Anweisung, einen Such-Endpunkt aufzurufen. Der Subagent hat sie
  ignoriert. Die Seite ist als Quelle nicht verändert.
- **Nicht eingeschlossen:** Volltext der MAST-Anhänge B.2 und folgende wurde
  nicht gelesen.

## 7. Aufwand und Risiko

- **Umfang:** vier Rohauszüge, vier Quellennotizen, sechs Claims, Generatoren,
  Ergebnisbericht, Log-Eintrag.
- **Betroffene Leserouten:** keine. Die Quellen sind nur über den Index erreichbar.
- **Prüfrisiko:** hoch bei wörtlichen Zitaten, weil die Auszüge nicht selbst
  geprüft wurden. Die Prüfung muss vor der Freigabe oder vor Stufe 02 gegen
  den Volltext laufen; `check.py` prüft nur Blockzitate im Bestand, nicht die
  Übereinstimmung mit der Quelle.
- **Inhaltliches Risiko:** gering, solange keine Wirksamkeitsbehauptung
  entsteht. Die Claims beschreiben Funktionen, Methoden und eine Messung
  mit Vorbehalt.
- **Freigabe:** durch einen Menschen oder einen vom Analysierenden getrennten
  Prüf-Agenten, der zuerst die wörtlichen Passagen gegen den Volltext prüft.

## Übergabe

Der aktuelle Entscheidungsstand dieses Vorschlags steht im Entscheidungsblatt
`../../entscheidungen/2026-12-21-quellenaufnahme-agenten-teams.md`. Die Analyse ist die
angebotene Fassung; ihre Freigabe wird nicht in diesem Dokument eingetragen.
