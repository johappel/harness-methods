---
type: pflege-analyse
id: 2026-12-20-agenten-schwaerme-mehr-agenten-nur-fuer-unabhaen
status: wartet_auf_freigabe
analysiert: 2026-12-20
auftrag: "../../anfragen/2026-12-20-agenten-schwaerme-mehr-agenten-nur-fuer-unabhaen.md"
---
# Pflegeanalyse: Agenten-Schwärme – Mehr Agenten nur für unabhängige Arbeit

## 1. Einordnung

**Neuaufnahme eines eigenständigen Konzepts, gestützt auf eine neue Quelle.**
Die Sessionfrage „Welche Methoden gibt es zu Agent Swarms?“ trifft auf eine
Lücke: Das Bundle enthält 14 Konzepte, aber keines über arbeitsteiliges Arbeiten
mehrerer Agenten. Verwandt sind [03 Kontext-Kuratierung](../../../concepts/03_kontext-kuratierung.md)
(getrennte Subagenten entlasten den Kontext) und
[14 Graph-Orchestrierung](../../../concepts/14_graph-orchestrierung.md)
(Kontrollfluss, Zustand, Nebenläufigkeit). Beides sind keine Antwort auf die
Frage, **wann** sich mehrere Agenten für welche Art von Aufgabe lohnen und
**wie** Aufträge, Übergaben und Prüfung geschnitten sein müssen.

Das ist kein neues Werkzeug, sondern ein eigenständiges Arbeitsmuster:
Agentische Arbeitsteilung. Die Kernidee ist die Entscheidung über Zuschnitt,
Parallelität und Kosten – nicht die Bedienung eines bestimmten Produkts. Die
neue Quelle ist der Anthropic-Engineeringbeitrag „How we built our multi-agent
research system“ (2025-06-13), ein Anbieter-Praxisbericht über das eigene
Research-Produkt. Er liefert wörtliche Belege für Aufbau, Grenzen, Kosten,
Delegationsauftrag, Aufwandsskalierung, Artefaktübergabe und synchrone
Flaschenhälse. Die Aussagen sind begrenzt gültig (ein Anbieter, ein
Rechercheprodukt); das Konzept erhält deshalb `beleglage: begrenzt` und
`reife: aufkommend`.

Nicht eigenständig wären: eine Tool-Liste (langweilige Bedienungsanleitung),
eine reine Ergänzung von 14 (dort geht es um Runtime, nicht um Zuschnitt) oder
eine Kopie der Anthropic-Zahlen ohne Konzept.

## 2. Strukturelle Nachbarschaft (ICM-Linkgraph)

Aus `_meta/graph.jsonl`, Stand vor Inventur:

- `concepts/03_kontext-kuratierung.md` verlinkt auf `claims/kontext-ist-endlich.md`,
  `sources/anthropic-context.md`, `sources/claude-code.md`,
  `sources/openai-harness.md` und die Konzepte 04, 02, 08. Eingehend heißt es
  „Verwandtes Konzept“ von 04. Die inhaltlich tragende Verbindung ist:
  getrennte Agentenkontexte sind eine Kontext-Technik und nur so gut wie der
  kuratierte Auftrag.
- `concepts/14_graph-orchestrierung.md` verlinkt auf `claims/langgraph-rolle.md`,
  `sources/langgraph-docs.md`, `_meta/beziehungen.md` und die Konzepte 04, 05,
  08, 09, 11. Es fragt, wann eine Runtime für Zustand, Schleifen und
  Wiederaufnahme nötig ist – nicht, wann mehrere Agenten überhaupt tragen.
- Andere Konzepte behandeln Autonomie (07), Prüfungen (08), Leitplanken (09)
  und Verantwortung (11), aber keines Agentenzahl, Arbeitsteilung oder
  Delegationsmuster.

Geplante Navigationskanten: neue Notiz → 03, 08, 09, 14 (sowie Claims und
Quelle); 03 und 14 → neue Notiz. `CONTEXT.md` erhält die neue Route.

## 3. Inhaltliche Nachbarschaft (kuratierte Sinnebene)

Zeilen aus `_meta/beziehungen.md`, die die berührten Konzepte betreffen
(Auszug mit den einschlägigen Beziehungen):

- `kontext-kuratierung` (Von): `baut_auf spec-first`; `baut_auf repo-als-gedaechtnis`;
  `verstaerkt ausfuehrbare-pruefungen`; `spannt repo-als-gedaechtnis`;
  `bedacht_in graph-orchestrierung`. Als Nach: `repo-als-gedaechtnis verstaerkt kontext-kuratierung`.
- `graph-orchestrierung`: `baut_auf ausfuehrbare-pruefungen`; als Nach/Querschnitt:
  `kontext-kuratierung bedacht_in graph-orchestrierung`,
  `deterministische-leitplanken bedacht_in graph-orchestrierung`,
  `sicherheit-als-pflichtpruefung bedacht_in graph-orchestrierung`,
  `menschliche-verantwortung bedacht_in graph-orchestrierung`.

Die bestehenden Zeilen bleiben unverändert. Die neue Notiz ist zu klein und zu
praktisch, um 14 zu ersetzen; ihre Querschnittsthemen sind Kontext, Prüfungen,
Leitplanken, Sicherheit und Verantwortung. Vorgeschlagene neue Zeilen:

| Von | Typ | Nach | Warum |
|---|---|---|---|
| `agenten-schwaerme` | `baut_auf` | `kontext-kuratierung` | Getrennte Agentenkontexte entlasten den Lead nur, wenn jeder Teilauftrag knapp, vollständig und auf sein Ergebnisformat kuratiert ist. |
| `agenten-schwaerme` | `baut_auf` | `ausfuehrbare-pruefungen` | Parallele oder getrennte Agentenbeiträge werden erst integrierbar, wenn Tests und Abnahmekriterien sie unabhängig prüfen. |
| `sicherheit-als-pflichtpruefung` | `bedacht_in` | `agenten-schwaerme` | Mehr Agenten mit Werkzeugzugriff vergrößern die Angriffsfläche; Rechte, Datenzugriffe und Budgets müssen pro Agent und Pfad begrenzt sein. |
| `deterministische-leitplanken` | `bedacht_in` | `agenten-schwaerme` | Konkurrierende Agenten brauchen mechanische Grenzen für Dateien, Werkzeuge und Budgets; Anweisungen ersetzen keine Sperren. |
| `menschliche-verantwortung` | `bedacht_in` | `agenten-schwaerme` | Auch bei vielen Agenten braucht es einen benannten Eigentümer, der Zuschnitt, Freigabe und Ergebnis verantwortet. |

Keine Beziehung zu `graph-orchestrierung` im Register: Die neue Notiz nennt 14
nur als Navigationshilfe; die Runtime-Frage bleibt dort eigenständig.

## 4. Vorgeschlagenes Delta

| Datei | Aktion | Inhalt / Bezug |
|---|---|---|
| `sources/raw/anthropic-multiagent.md` | neu | Gekürzter wörtlicher Rohauszug zu den Ankern `definition` (Kontextsatz), `orchestrator-worker`, `grenzen`, `eignung`, `koordination`, `kosten`, `delegationsauftrag`, `aufwand`, `artefakte`, `synchronitaet`, `interne-evaluation`. Wortlaut aus dem unten genannten Abruf; Hervorhebungen/Links entfernt, Zeichensetzung unverändert. |
| `sources/anthropic-multiagent.md` | neu | Quellennotiz nach Quellenvorlage: Typ Anbieterdokumentation, 2025-06-13, Abruf 2026-12-20. Kernaussagen zu Orchestrator-Worker, Eignungsgrenzen, Tokenkosten, Aufwand, Delegationsauftrag, Artefakten, Synchronität und interner Evaluation; Grenzen: ein Anbieterbericht über ein Rechercheprodukt, Zahlen nicht unabhängig nachprüfbar, teils zeitgebunden. Verweist auf das neue Konzept. |
| `claims/orchestrator-worker.md` | neu | Behauptung: Anthropic beschreibt sein Research-System als Orchestrator-Worker-Aufbau – ein Lead-Agent koordiniert und delegiert an spezialisierte, parallel arbeitende Subagenten. Wörtlicher Beleg, Prüfung, sichere Formulierung, Grenzen. |
| `claims/schwarm-grenzen.md` | neu | Behauptung: Mehr-Agenten-Systeme gehen laut Anthropic mit rascher wachsender Koordinationskomplexität einher; Aufgaben mit gemeinsamem Kontext oder vielen Abhängigkeiten – laut Beitrag die meisten Coding-Aufgaben – passen schlecht, während stark parallelisierbare Aufgaben mit großem Informationsumfang und vielen Werkzeugen gut passen. Drei wörtliche Belege. |
| `claims/schwarm-kosten.md` | neu | Behauptung: In Anthropics Daten verbrauchen Agenten rund 4× so viele Token wie Chats, Multi-Agenten-Systeme rund 15×; wirtschaftlich sinnvoll nur bei ausreichend hohem Aufgabenwert. Wörtlicher Beleg. |
| `claims/delegationsauftrag.md` | neu | Behauptung: Jeder Subagent braucht Ziel, Ausgabeformat, Hinweise zu Werkzeugen und Quellen sowie klare Aufgabengrenzen; sonst entstehen Doppelarbeit, Lücken oder fehlende Information. Wörtlicher Beleg. |
| `claims/schwarm-aufwand.md` | neu | Behauptung: Anthropic nutzt für sein Research-System Aufwandsregeln nach Aufgabenkomplexität (einfache Faktenfrage: 1 Agent mit 3-10 Werkzeugaufrufen; direkte Vergleiche: 2-4 Subagenten mit 10-15 Aufrufen; komplexe Recherche: mehr als 10 Subagenten). Wörtlicher Beleg, ausdrücklich systemspezifisch begrenzt. |
| `claims/artefakt-uebergabe.md` | neu | Behauptung: Anthropic empfiehlt für bestimmte Ergebnisse ein Artefaktmuster – Subagenten speichern in externen Systemen und geben nur leichte Verweise an den Koordinator; das vermeide Informationsverlust und Token-Overhead. Wörtlicher Beleg. |
| `claims/schwarm-synchronitaet.md` | neu | Behauptung: Anthropics Lead-Agenten führen Subagenten synchron aus; das vereinfacht Koordination, erzeugt aber Flaschenhälse bei Steuerung, Zusammenarbeit und Informationsfluss. Wörtlicher Beleg. |
| `concepts/15_agenten-schwaerme.md` | neu | Konzept nach Vorlage, ID `agenten-schwaerme`, Cluster `arbeitsweise`, `reife: aufkommend`, `beleglage: begrenzt`, `quellen: [anthropic-multiagent]`. Kernidee: Mehrere Agenten sind eine Arbeitsteilungs- und Kostenentscheidung; sie tragen vor allem bei unabhängigen, parallel bearbeitbaren Scheiben mit getrennten Kontexten. Abschnitte: Kurz gesagt; Worum es geht (Orchestrator-Worker, keine schwarmintelligente Selbstorganisation, Kosten/Abhängigkeiten); So setzt man es um (unabhängige Scheiben schneiden; vollständiger Delegationsauftrag; Aufwand begrenzen; Übergabe als Datei-Artefakt; unabhängige Prüfung; Flaschenhals/Abbruch einplanen); Wo es endet (Anbieterbericht, zeitgebundene Aussagen, kein universeller Schwellenwert, Missbrauchsrisiko „mehr Agenten“); Belege und Verbindungen. |
| `_meta/beziehungen.md` | ändern | Die fünf Zeilen aus Abschnitt 3 unter `## Beziehungen` anhängen; sonst unverändert. |
| `CONTEXT.md` | ändern | Zeile 13: „14 Konzepte“ → „15 Konzepte“. Am Ende der Route „Neu bauen“ und der Route „Team einführen“ je ein Satz mit Link auf `concepts/15_agenten-schwaerme.md`. Keine weitere Umstrukturierung. |
| `concepts/03_kontext-kuratierung.md` | ändern | In der letzten Zeile „Verwandte Konzepte“ den Link auf 15 Agenten-Schwärme anhängen. Kein Fließtext-, Claim- oder Frontmatter-Wechsel. |
| `concepts/14_graph-orchestrierung.md` | ändern | In der letzten Zeile „Belege und Verbindungen“ den Link auf 15 Agenten-Schwärme anhängen. Kein Fließtext-, Claim- oder Frontmatter-Wechsel. |
| generierte Dateien | neu gebaut | `_meta/graph.jsonl`, `_meta/viz.html`, `concepts/_index.md`, `sources/_index.md`, `claims/_index.md`, `_meta/beziehungen.html`, `_meta/beziehungen.svg`, `_meta/check.md` mit den Werkzeugen neu erzeugen; nicht von Hand bearbeiten. |
| `pflege/02_anwenden/output/2026-12-20-agenten-schwaerme-mehr-agenten-nur-fuer-unabhaen.md` | neu | Ergebnisbericht nach Vorlage; `status: umgesetzt` erst nach bestandener Prüfung und Nachkontrolle. |
| `log.md` | ändern | Eintrag `## 2026-12-20 — 2026-12-20-agenten-schwaerme-mehr-agenten-nur-fuer-unabhaen` anhängen. |

### Beabsichtigter Inhalt der neuen Quellenbelege (wörtlich, wie im Rohauszug)

- `orchestrator-worker`: „Our Research system uses a multi-agent architecture with an orchestrator-worker pattern, where a lead agent coordinates the process while delegating to specialized subagents that operate in parallel.“
- `grenzen`: „Further, some domains that require all agents to share the same context or involve many dependencies between agents are not a good fit for multi-agent systems today. For instance, most coding tasks involve fewer truly parallelizable tasks than research, and LLM agents are not yet great at coordinating and delegating to other agents in real time.“
- `eignung`: „We’ve found that multi-agent systems excel at valuable tasks that involve heavy parallelization, information that exceeds single context windows, and interfacing with numerous complex tools.“
- `koordination`: „Multi-agent systems have key differences from single-agent systems, including a rapid growth in coordination complexity.“
- `kosten`: „In our data, agents typically use about 4× more tokens than chat interactions, and multi-agent systems use about 15× more tokens than chats. For economic viability, multi-agent systems require tasks where the value of the task is high enough to pay for the increased performance.“
- `delegationsauftrag`: „Each subagent needs an objective, an output format, guidance on the tools and sources to use, and clear task boundaries. Without detailed task descriptions, agents duplicate work, leave gaps, or fail to find necessary information.“
- `aufwand`: „Agents struggle to judge appropriate effort for different tasks, so we embedded scaling rules in the prompts. Simple fact-finding requires just 1 agent with 3-10 tool calls, direct comparisons might need 2-4 subagents with 10-15 calls each, and complex research might use more than 10 subagents with clearly divided responsibilities.“
- `artefakte`: „Rather than requiring subagents to communicate everything through the lead agent, implement artifact systems where specialized agents can create outputs that persist independently. Subagents call tools to store their work in external systems, then pass lightweight references back to the coordinator. This prevents information loss during multi-stage processing and reduces token overhead from copying large outputs through conversation history.“
- `synchronitaet`: „Currently, our lead agents execute subagents synchronously, waiting for each set of subagents to complete before proceeding. This simplifies coordination, but creates bottlenecks in the information flow between agents. For instance, the lead agent can’t steer subagents, subagents can’t coordinate, and the entire system can be blocked while waiting for a single subagent to finish searching.“
- `interne-evaluation`: „Our internal evaluations show that multi-agent research systems excel especially for breadth-first queries that involve pursuing multiple independent directions simultaneously. We found that a multi-agent system with Claude Opus 4 as the lead agent and Claude Sonnet 4 subagents outperformed single-agent Claude Opus 4 by 90.2% on our internal research eval.“

Herkunft: `https://www.anthropic.com/research/multi-agent-research-system`, abgerufen
am 2026-12-20; veröffentlicht am 2025-06-13. Der Rohauszug kürzt nur; er
übersetzt nicht und interpretiert nicht. Die Zuordnung zu Ankern ist redaktionell.

### Präzisierung der Konzeptabsicht

- **Kurz gesagt:** Mehrere Agenten sind kein Qualitätsversprechen, sondern eine
  Arbeitsteilungs- und Kostenentscheidung; sie tragen vor allem bei unabhängigen,
  parallel bearbeitbaren Scheiben mit getrennten Kontexten.
- **Worum es geht:** Orchestrator-Worker als Praxisform; getrennte Kontexte
  entlasten, aber gemeinsamer Kontext und Abhängigkeiten begrenzen den Nutzen;
  „Schwarm“ meint hier beauftragte Arbeitsteilung, keine schwarmintelligente
  Selbstorganisation.
- **So setzt man es um:** (1) unabhängige Scheiben schneiden, Schreibbereiche
  trennen; (2) vollständigen Delegationsauftrag schreiben (Ziel, Ergebnisformat,
  Werkzeuge/Quellen, Grenzen, Abnahme); (3) Aufwand und Agentenzahl begrenzen
  (mit den systemspezifischen Anthropic-Zahlen als Anhaltspunkt, nicht als
  Übertragungsregel); (4) Ergebnisse als persistente Artefakte übergeben und
  nur leichte Verweise an den Lead geben; (5) mit Abnahmekriterien und
  ausführbaren Prüfungen integrieren; (6) Flaschenhals synchroner Ausführung,
  Abbruch und Zuständigkeit einplanen.
- **Wo es endet:** ein Anbieter-Praxisbericht über ein Rechercheprodukt;
  zeitgebundene und systembezogene Aussagen; die genannten Zahlen sind keine
  unabhängig geprüften allgemeinen Schwellenwerte; gemeinsamer Zustand und
  viele Abhängigkeiten bleiben schlecht geeignet; mehr Agenten erhöhen
  Koordinations- und Tokenaufwand; die interne 90,2-%-Evaluation ist kein
  Nachweis für Softwareentwicklung.
- **Belege und Verbindungen:** Links auf die sieben neuen Claims, die neue
  Quelle und die verwandten Konzepte 03, 08, 09, 14; die Navigationsliste ist
  keine typisierte Beziehung.

## 5. Beziehungsdelta

| Von | Typ | Nach | Warum |
|---|---|---|---|
| `agenten-schwaerme` | `baut_auf` | `kontext-kuratierung` | Getrennte Agentenkontexte entlasten den Lead nur, wenn jeder Teilauftrag knapp, vollständig und auf sein Ergebnisformat kuratiert ist. |
| `agenten-schwaerme` | `baut_auf` | `ausfuehrbare-pruefungen` | Parallele oder getrennte Agentenbeiträge werden erst integrierbar, wenn Tests und Abnahmekriterien sie unabhängig prüfen. |
| `sicherheit-als-pflichtpruefung` | `bedacht_in` | `agenten-schwaerme` | Mehr Agenten mit Werkzeugzugriff vergrößern die Angriffsfläche; Rechte, Datenzugriffe und Budgets müssen pro Agent und Pfad begrenzt sein. |
| `deterministische-leitplanken` | `bedacht_in` | `agenten-schwaerme` | Konkurrierende Agenten brauchen mechanische Grenzen für Dateien, Werkzeuge und Budgets; Anweisungen ersetzen keine Sperren. |
| `menschliche-verantwortung` | `bedacht_in` | `agenten-schwaerme` | Auch bei vielen Agenten braucht es einen benannten Eigentümer, der Zuschnitt, Freigabe und Ergebnis verantwortet. |

Geänderte bestehende Beziehungen: keine. Gelöschte Beziehungen: keine.
Die Zeilenzahl im Register steigt von 38 auf 43.

## 6. Nicht ändern / offen

- **Nicht ändern:** Produktabsicht, Spec-first, alle anderen Konzepte, alle
  bestehenden Claims und Quellen, Templates, Werkzeuge, Regeln. Insbesondere
  kein Umbau der Cluster und keine neue Tool-Rangliste.
- **Nicht behauptet:** allgemeine Produktivitätssteigerung durch mehr Agenten;
  Übertragbarkeit der Anthropic-Zahlen auf Coding; schwarmintelligente
  Selbstorganisation als Merkmal des Musters.
- **Offen für später:** unabhängige Studien zur Übertragbarkeit auf
  Softwareentwicklung; eigene Messung im konkreten Team; konkrete
  Harness-Bedienung (Subagenten, Workflows, Team-Aufgabenboard) gehört in eine
  eigene Betriebs-/Methodenausarbeitung und nicht in diese quellenkundliche
  Konzeptnotiz. Die konkrete Ausarbeitung „Fan-out mit Prüf-Pipeline“ für DSH
  wird separat in der Antwort zur Sessionfrage geliefert und ändert dieses
  Delta nicht.
- **Quellenwahl:** nur eine neue Quelle; der bereits vorhandene Anthropic-
  Kontextbeitrag bleibt unangetastet und wird nicht als Beleg für die neue
  Konzeptnotiz verwendet.

## 7. Aufwand und Risiko

- **Umfang:** 1 Rohauszug, 1 Quellennotiz, 7 Claims, 1 Konzept, 5
  Beziehungszeilen, drei kleine Navigationsänderungen (`CONTEXT.md`, 03, 14),
  1 Pflege-Ergebnis, 1 Log-Eintrag; danach Generatoren und `check.py`.
- **Betroffene Leserouten:** Route „Neu bauen“ und „Team einführen“ erhalten je
  einen Verweis; die Konzeptübersicht erhält die 15. Zeile.
- **Prüfrisiko:** wörtliche Zitate gegen den Rohauszug (Bindestriche,
  typografische Apostrophe, ×-Zeichen); `check.py` prüft normalisierte
  Blockzitate, Anker und Links. Der Rohauszug wird aus dem Abruf kopiert, nicht
  aus dem Gedächtnis. Zahlen stehen in Claims, nicht unlinkiert im Konzept.
- **Inhaltliches Risiko:** Die Quelle ist Anbieter-Praxisbericht; das Konzept
  markiert das in Frontmatter, Fließtext und „Wo es endet“. Keine
  Übertragbarkeitsbehauptung; keine unbegründeten typisierten Beziehungen.
- **Freigabe:** durch einen vom analysierenden Lead getrennten Prüf-Agenten;
  dieser prüft Einordnung, Vollständigkeit des Deltas, Belege und
  Verhältnismäßigkeit und trägt die Entscheidung in `## Freigabe` ein.

## Freigabe

<!-- Diesen Abschnitt füllt ausschließlich die freigebende Person oder ein getrennt benannter Prüf-Agent aus. -->

entscheidung: freigegeben
freigegeben_von: Prüf-Agent `pruefer` (getrennt vom analysierenden Lead)
freigegeben_am: 2026-12-20
anmerkung: Einordnung, Quellenwörtlichkeit (alle zehn Zitate einschließlich 4×, 15× und 90,2 % am 2026-12-20 geprüft) und das vorgeschlagene Beziehungsdelta tragen. Auflagen: (1) Die im Konzept geplante Zahl 90,2 % braucht einen zuständigen Claim – als achten Claim zur rein internen Research-Evaluation mit Grenzen aufnehmen und alle Zählungen anpassen oder die Zahl streichen. (2) Claims enger an die Quelle binden: 10–15 Aufrufe je Subagent, synchrone Ausführung als derzeitigen Stand und Coding nur als Beispiel für geringere Parallelisierbarkeit nennen, nicht mit gemeinsamem Kontext oder vielen Abhängigkeiten gleichsetzen; als Anthropics Praxis in seinem Research-System attribuieren.
