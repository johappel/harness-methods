---
type: pflege-analyse
id: 2026-12-20-icm-als-eigenes-konzept
status: wartet_auf_freigabe
analysiert: 2026-12-20
auftrag: "../../anfragen/2026-12-20-icm-als-eigenes-konzept.md"
---
# Pflegeanalyse: ICM als eigenes Konzept

## 1. Einordnung

**Neuaufnahme eines eigenständigen Konzepts.** Der Hinweis ist berechtigt: ICM
wird im Bestand bereits vorausgesetzt und zweimal beiläufig als Methode genannt
([Claim: LangGraph ist Runtime, nicht Methode](../../../claims/langgraph-rolle.md),
[Konzept 14](../../../concepts/14_graph-orchestrierung.md)), hat aber keinen
eigenen Konzeptknoten. Die Methode, die den Aufbau dieses Wissens-Bundles trägt,
ist damit im Konzeptregal nicht selbst erklärt und in Index, Linkgraph und
Sinn-Graph nicht als eigener Knoten auffindbar.

Das ist kein neues Werkzeug, sondern eine Methode mit eigener Kernidee: Sie
organisiert mehrstufige Agentenarbeit durch Dateisystemstruktur statt durch
Framework-Code. Diese Idee ist eigenständig genug für eine Konzeptnotiz und
keinesfalls nur eine Ergänzung von [14 Graph-Orchestrierung](../../../concepts/14_graph-orchestrierung.md);
sie ist auch von [15 Agenten-Schwärme](../../../concepts/15_agenten-schwaerme.md)
zu unterscheiden (ein orchestrierender Agent mit Stufenverträgen statt
arbeitsteiliger Subagenten).

Ein neues Cluster „Methoden“ wird **nicht** eingeführt. Das bestehende Schema
kennt vier Cluster; ICM wird als Arbeitsweise in `arbeitsweise` eingeordnet.
Die eigene Note trägt die nächste freie Nummer 16.

## 2. Strukturelle Nachbarschaft (ICM-Linkgraph)

Ausgangslage in `_meta/graph.jsonl`:

- [14 Graph-Orchestrierung](../../../concepts/14_graph-orchestrierung.md) ist der
  einzige Konzeptknoten, der ICM ausdrücklich nennt: in der Tabellenüberschrift
  „Dateibasiert in ICM“. Seine ausgehenden Links führen zu
  [Claim langgraph-rolle](../../../claims/langgraph-rolle.md),
  [Quelle langgraph-docs](../../../sources/langgraph-docs.md),
  [Beziehungsregister](../../../_meta/beziehungen.md) und den Konzepten 04, 05,
  08, 09, 11 und 15; 15 verlinkt umgekehrt auf 14. Kein Link führt von 14 zu
  einer ICM-Erklärung, weil es sie bisher nicht gibt.
- Die für ICM einschlägigen vorhandenen Konzepte sind
  [03 Kontext-Kuratierung](../../../concepts/03_kontext-kuratierung.md)
  (Kontextzuschnitt, Schichtung, kleines Einstiegsfile),
  [04 Repository als Gedächtnis](../../../concepts/04_repo-als-gedaechtnis.md)
  (Dateien als Zustand und versionierbare Übergabe),
  [05 Kleine Batches](../../../concepts/05_kleine-batches.md)
  (kleine, prüfbare Schritte),
  [08 Ausführbare Prüfungen](../../../concepts/08_ausfuehrbare-pruefungen.md)
  (belastbare Prüfsignale),
  [11 Menschliche Verantwortung](../../../concepts/11_menschliche-verantwortung.md)
  (Prüfen und Freigeben durch Menschen) und 14 (Runtime-Abgrenzung).
- [Claim langgraph-rolle](../../../claims/langgraph-rolle.md) erwähnt ICM im
  Abschnitt „Grenzen“ als kombinierbare Methode; [Quelle langgraph-docs](../../../sources/langgraph-docs.md)
  grenzt es ausdrücklich als eigene Einordnung von der LangGraph-Dokumentation ab.
  Beide bleiben unverändert.
- Es gibt **keinen** Knoten `interpretable-context-methodology` und keine
  einschlägige Source- oder Claim-Seite. Die neue Quelle braucht deshalb einen
  eigenen Rohauszug und eigene Claims; der bestehende LangGraph-Claim ist kein
  Beleg für ICM.

Die neue Konzeptnotiz verlinkt auf die neuen Claims und die neue Quelle, auf
den Sinn-Graphen und auf die verwandten Konzepte 03, 04, 05, 08, 11 und 14.
[Konzept 14](../../../concepts/14_graph-orchestrierung.md) erhält einen
verweisenden Link auf 16; damit wird die vorhandene Erwähnung auflösbar. Der
ICM-Linkgraph wird anschließend aus den Markdown-Links neu gebaut.

## 3. Inhaltliche Nachbarschaft (kuratierte Sinnebene)

Das Register enthält bisher 43 Zeilen. Direkt einschlägige vorhandene Zeilen
sind:

| Von | Typ | Nach | Warum |
|---|---|---|---|
| `graph-orchestrierung` | `baut_auf` | `ausfuehrbare-pruefungen` | Persistente Schleifen und Verzweigungen brauchen Tests und Evaluationen. |
| `kontext-kuratierung` | `bedacht_in` | `graph-orchestrierung` | Auch eine Runtime braucht Auswahl und Begrenzung des Kontexts. |
| `menschliche-verantwortung` | `bedacht_in` | `graph-orchestrierung` | Human-in-the-loop braucht Eigentümer und Freigabekriterien. |
| `kontext-kuratierung` | `baut_auf` | `spec-first` | Ziel, Abnahmekriterien und Nicht-Ziele bestimmen den relevanten Kontext. |
| `kontext-kuratierung` | `baut_auf` | `repo-als-gedaechtnis` | Abrufbarer Kontext braucht ein versioniertes Repository-Gedächtnis. |
| `repo-als-gedaechtnis` | `verstaerkt` | `kontext-kuratierung` | Einstiegskarten und Pfade machen selektives Laden effizient. |
| `menschliche-verantwortung` | `bedacht_in` | `ausfuehrbare-pruefungen` | Menschen beurteilen, ob Tests die Absicht treffen. |

Keine bestehende Zeile wird geändert oder gelöscht. Die neue Methode braucht
aber eigene typisierte Beziehungen, weil die bloße Erwähnung in Konzept 14
keine inhaltliche Einordnung ersetzt. Vorgeschlagen sind fünf Zeilen
(Abschnitt 5): zwei `baut_auf`-Bezüge zu den tragenden vorhandenen Konzepten,
zwei `bedacht_in`-Querschnittsanliegen an die neue Methode und eine
`spannt`-Beziehung zur Graph-Orchestrierung. Die Spannung ist die im Paper
selbst benannte Abwägung zwischen dateibasierter, sequenzieller Methode und
Runtime für Nebenläufigkeit und automatische Verzweigung – keine Aussage
„ICM gegen LangGraph“.

## 4. Vorgeschlagenes Delta

| Datei | Aktion | Inhalt / Bezug |
|---|---|---|
| `sources/raw/icm-paper.md` | neu | Gekürzter, wörtlicher Rohauszug aus arXiv:2603.16021v2 mit den Ankern `abstract`, `design-principles`, `architecture`, `grenzen` und `evidenz`. Hervorhebungen, Links und Zitationsmarker entfernt; Wortlaut und Zeichensetzung beibehalten. Der Auszug belegt die fünf Gestaltungsprinzipien, die Stufen- und Kontextarchitektur, die Anwendungsgrenzen und die Evidenzgrenzen. |
| `sources/icm-paper.md` | neu | Quellennotiz nach Vorlage, Key `icm-paper`: arXiv-Preprint (v2, 18. März 2026) von Jake Van Clief und David McDermott, 28 Seiten. Kernaussagen zu Methode, Stufenvertrag, Anwendungsbereich und Evidenz; Grenzen: Preprint, frühe Praktikererfahrungen, eine Modellfamilie, Mehrheit Content-Produktion. Verweist auf Konzept 16 und die verwandten Konzepte. |
| `claims/icm-methode.md` | neu | Behauptung: ICM orchestriert mehrstufige Agentenarbeit durch Dateisystemstruktur statt durch Framework-Code – nummerierte Ordner als Stufen, Markdown-Dateien für Prompts und Kontext, lokale Skripte für mechanische Arbeit. Beleg aus dem Abstract; `beleglage: begrenzt` (Selbstbeschreibung eines Preprints). |
| `claims/icm-stufenvertrag.md` | neu | Behauptung: ICM gliedert den Kontext in fünf Schichten, begrenzt ihn je Stufe über einen Stufenvertrag mit Inputs-Tabelle und macht jeden Zwischenstand zur les- und bearbeitbaren Datei. Belege aus den Abschnitten zu Architektur und Gestaltungsprinzipien; `beleglage: begrenzt`. |
| `claims/icm-grenzen.md` | neu | Behauptung: ICM ist für sequenzielle, menschlich geprüfte Workflows gedacht und kein Ersatz für Multi-Agenten-Frameworks bei Echtzeit-Kollaboration, hoher Nebenläufigkeit oder komplexer automatischer Verzweigung. Belege aus „Where This Does Not Work“; `beleglage: begrenzt`. |
| `claims/icm-evidenz.md` | neu | Behauptung: Für ICM liegen keine kontrollierten Vergleichsdaten vor; die berichteten Praktikererfahrungen sind selbstberichtet, die Community ist selbstgewählt und die Tests nutzten eine einzige Modellfamilie. Belege aus „Threats to Validity“ und „Early Practitioner Experience“; `beleglage: begrenzt`. |
| `concepts/16_interpretable-context-methodology.md` | neu | Konzept nach Vorlage: ID `interpretable-context-methodology`, Nummer 16, Cluster `arbeitsweise`, `reife: aufkommend`, `beleglage: begrenzt`, `aktualisiert: 2026-12-20`, `quellen: [icm-paper]`. Kernidee: Dateisystemstruktur statt Framework-Code für sequenzielle, wiederholbare, menschlich geprüfte Agentenarbeit. Abschnitte: Kurz gesagt; Worum es geht (fünf Schichten, Stufenvertrag, ein orchestrierender Agent); So setzt man es um (kleiner Einstieg, Stufenordner mit Vertrag, Kontext zuschneiden, bearbeitbare Zwischenstände, lokale Skripte, Fabrik/Produkt trennen); Wo es endet (Anwendungsgrenzen, Evidenzgrenzen, keine Garantie durch Dateien); Belege und Verbindungen. |
| `_meta/beziehungen.md` | ändern | Die fünf Zeilen aus Abschnitt 5 unter `## Beziehungen` anhängen; sonst unverändert. `aktualisiert` bleibt 2026-12-20. |
| `CONTEXT.md` | ändern | Zeile 13: „15 Konzepte“ → „16 Konzepte“; Zeile 17: „43 typisierte, begründete Beziehungen“ → „48 typisierte, begründete Beziehungen“. Am Ende der Route „Team einführen“ ein Satz mit Link auf das neue Konzept als Einstieg für den Aufbau eines dateibasierten Agenten-Arbeitsbereichs. Keine weitere Umstrukturierung und keine neue Route. |
| `concepts/14_graph-orchestrierung.md` | ändern | In der Tabellenüberschrift „Dateibasiert in ICM“ den Link auf `16_interpretable-context-methodology.md` setzen und in der letzten Zeile „Verwandte Konzepte“ den Link auf 16 anhängen. Kein Fließtext-, Claim- oder Frontmatter-Wechsel. |
| `_tools/index.py` | ändern | Nur die zwei Darstellungseinträge für den neuen Registerknoten ergänzen: `NODE_LABELS["interpretable-context-methodology"] = ["ICM –", "Kontextmethodik"]` und `NODE_CENTERS["interpretable-context-methodology"] = (1020, 300)` (freie Mitte zwischen oberer und unterer Reihe des Clusters `arbeitsweise`, ohne Kartenüberlappung). Keine weitere Logik- oder Layoutänderung. |
| `concepts/_index.md`, `claims/_index.md`, `sources/_index.md`, `_meta/beziehungen.html`, `_meta/beziehungen.svg`, `_meta/graph.jsonl`, `_meta/viz.html` | neu erzeugt | Werden ausschließlich mit den vorgesehenen Werkzeugen neu gebaut: `python -I _tools/links.py --skip sources --skip claims --skip _meta --skip pflege --graph _meta/graph.jsonl`, `python -I _tools/viz.py _meta/graph.jsonl -o _meta/viz.html`, `python -I _tools/index.py`. Nicht von Hand bearbeiten. |
| `_meta/beziehungen-vorschau.png`, `_meta/viz-vorschau.png` | neu erzeugt | Nach dem Neuaufbau per Chrome headless aus den aktuellen HTML-Dateien als Screenshot erzeugen und visuell prüfen; Größen wie bisher (1600×1140 bzw. 1600×1000). Keine manuelle Bildbearbeitung. |
| `_meta/check.md` | neu erzeugt | `python -I _tools/check.py`; muss mit `pass` beginnen. Erwartet: 50 veröffentlichte Notizen, 16 Konzeptknoten, 48 typisierte Beziehungen. |
| `pflege/02_anwenden/output/2026-12-20-icm-als-eigenes-konzept.md` | neu | Ergebnisbericht nach Vorlage; `status: umgesetzt` erst nach bestandener Prüfung und Nachkontrolle. |
| `log.md` | ändern | Eintrag `## 2026-12-20 — 2026-12-20-icm-als-eigenes-konzept` anhängen. |

### Präzisierung der Konzeptabsicht

- **Kurz gesagt:** ICM orchestriert mehrstufige Agentenarbeit durch
  Dateisystemstruktur statt durch Framework-Code: nummerierte Ordner markieren
  Stufen, Markdown-Dateien tragen Prompts und Kontext, lokale Skripte erledigen
  mechanische Arbeit. Das passt vor allem für sequenzielle, wiederholbare
  Abläufe, an denen ein Mensch die Zwischenstände prüft.
- **Worum es geht:** Van Clief und McDermott beschreiben ICM als Methode, die
  Framework-Orchestrierung durch Dateisystemstruktur ersetzt. Fünf Schichten
  (Identität, Aufgaben-Routing, Stufenvertrag, Referenzmaterial,
  Arbeitsartefakte) halten den Kontext klein. Der Stufenvertrag benennt die
  Inputs; der Output einer Stufe ist der Input der nächsten; ein Mensch kann
  jeden Zwischenstand lesen und ändern. ICM ist Methode, nicht Runtime und
  nicht einfach „viele Agenten“.
- **So setzt man es um:** (1) Einstieg und Landkarte klein halten; (2) jede
  Stufe als Ordner mit einem Job, eigener Nummer und eigenem Vertrag anlegen;
  (3) pro Stufe nur die im Vertrag genannten Dateien und Abschnitte laden,
  Referenzmaterial von Arbeitsartefakten trennen; (4) Zwischenstände als
  Markdown/JSON-Dateien führen und vor dem Weiterlauf menschlich prüfen lassen;
  (5) mechanische Schritte an lokale Skripte geben; (6) Fabrik (stabile Regeln,
  Vorlagen) vom Produkt des einzelnen Laufs trennen.
- **Wo es endet:** sequenziell und menschlich getaktet; Echtzeit-Kollaboration,
  hohe Nebenläufigkeit und komplexe automatische Verzweigung brauchen andere
  Infrastruktur. Die Beleglage ist begrenzt: Preprint, selbstberichtete
  Praktikererfahrungen aus einer selbstgewählten Community, keine kontrollierte
  Vergleichsstudie, eine Modellfamilie, Mehrheit Content-Produktion. Die
  Methode garantiert keine Qualität, Sicherheit oder Autonomie; sie macht
  Zwischenstände sichtbar und bearbeitbar.
- **Belege und Verbindungen:** Links auf die vier neuen Claims, die neue Quelle
  und die verwandten Konzepte 03, 04, 05, 08, 11 und 14; die Navigationsliste ist
  keine typisierte Beziehung.

### Beabsichtigter Inhalt der neuen Quellenbelege (wörtlich, wie im Rohauszug)

- `abstract`: „This paper presents Interpretable Context Methodology (ICM), a
  method that replaces framework-level orchestration with filesystem structure.
  Numbered folders represent stages. Plain markdown files carry the prompts and
  context that tell a single AI agent what role to play at each step. Local
  scripts handle the mechanical work that does not need AI at all.“
- `design-principles`: „ICM is built on five principles, each borrowed from
  established practice.“
- `one-stage-one-job`: „One stage, one job. Each stage in a workspace handles a
  single step of the workflow and writes its output to its own folder.“
- `layered-context-loading`: „Layered context loading. Agents load only the
  context they need for the current stage, following the principle that less
  irrelevant context means better model performance.“
- `edit-surface`: „Every output is an edit surface. The intermediate output of
  each stage is a file a human can open, read, edit, and save before the next
  stage runs.“
- `architecture`: „This is the filesystem doing the work that a framework would
  otherwise do in code. Stage sequencing is the folder numbering. Context
  scoping is the folder hierarchy. State management is the files on disk.
  Coordination between stages is one folder’s output being another folder’s
  input.“
- `stufenvertrag`: „Layer 2 is the control point of the entire system. Each
  stage contract includes an Inputs table that specifies exactly which files
  from Layers 3 and 4 the agent should load, and which sections of those files
  are relevant.“
- `grenzen`: „ICM is not a replacement for multi-agent frameworks in every
  context.“; „Real-time multi-agent collaboration, where agents need to
  communicate dynamically and respond to each other’s outputs in tight loops,
  requires the kind of message-passing infrastructure that AutoGen and similar
  frameworks provide. ICM’s sequential, file-based handoffs are too slow for
  this.“; „High-concurrency systems where many users hit the same pipeline
  simultaneously need proper queueing, state isolation, and deployment
  infrastructure. ICM is local-first by design. Scaling it to concurrent users
  would require building the infrastructure ICM was designed to avoid.“;
  „Workflows that require complex branching logic based on AI decisions
  mid-pipeline are awkward in ICM. A human can make branching decisions between
  stages (run stage 3a instead of 3b based on what they see in the stage 2
  output), but automated branching would require scripting that moves ICM
  toward being a framework itself.“
- `evidenz`: „The reported intervention patterns (30 of 33 practitioners
  observing a U-shape) are self-reported through conversation and have not been
  verified through controlled measurement.“; „No controlled comparison has been
  conducted between ICM’s staged context loading and a monolithic prompting
  approach on the same tasks, so the claim that scoped context improves output
  quality rests on the theoretical support from the “lost in the middle”
  literature and practitioner judgment rather than measured effect sizes.“;
  „All testing was conducted using a single model family (Claude Opus 4.6 and
  Sonnet 4.6).“; „While ICM has been adopted across content production,
  academic research, and policy analysis workflows, the majority of active use
  remains concentrated in content production.“

Herkunft: `https://arxiv.org/abs/2603.16021` (HTML-Fassung v2,
`https://arxiv.org/html/2603.16021v2`), abgerufen am 2026-12-20; v2 vom
18. März 2026. Der Rohauszug kürzt nur; er übersetzt nicht und interpretiert
nicht. Die Zuordnung zu Ankern ist redaktionell. Die zitierten Stellen werden
im Rohauszug ohne Hervorhebungen, Links und Zitationsmarker wiedergegeben, wie
in `_templates/quelle-raw.md` vorgesehen.

## 5. Beziehungsdelta

| Von | Typ | Nach | Warum |
|---|---|---|---|
| `interpretable-context-methodology` | `baut_auf` | `kontext-kuratierung` | ICM schneidet den Kontext je Stufe über Stufenverträge zu und trennt stabiles Referenzmaterial von Arbeitsartefakten; ohne diese Kuratierung tragen die Ordner keine Orientierung. |
| `interpretable-context-methodology` | `baut_auf` | `repo-als-gedaechtnis` | Ordner, Markdown-Dateien und versionierbare Zwischenstände sind bei ICM Zustand und Übergabe; das Repository ist sein Orchestrierungsmedium. |
| `ausfuehrbare-pruefungen` | `bedacht_in` | `interpretable-context-methodology` | Auch eine Stufenfolge braucht ein belastbares Fertig-/Nicht-fertig-Signal; lokale Skripte können mechanische Prüfungen übernehmen, menschliche Sichtprüfung allein trägt nicht alle Abnahmekriterien. |
| `menschliche-verantwortung` | `bedacht_in` | `interpretable-context-methodology` | ICM macht jeden Stufenoutput zur les- und bearbeitbaren Datei und setzt Prüfung an den Stufengrenzen voraus; Verantwortung ist Teil der Methode, nicht Nacharbeit. |
| `interpretable-context-methodology` | `spannt` | `graph-orchestrierung` | ICM ist sequenziell und dateibasiert; eine Graph-Runtime lohnt sich für Nebenläufigkeit, automatische Verzweigungen und Ausführungsgarantien. Die Wahl bleibt eine Abwägung, keine pauschale Ersetzung. |

Geänderte bestehende Beziehungen: keine. Gelöschte Beziehungen: keine. Die
Zeilenzahl im Register steigt von 43 auf 48.

## 6. Nicht ändern / offen

- **Nicht ändern:** alle anderen Konzepte, bestehende Claims und Quellen,
  Templates, Prüf- und Indexlogik (bis auf die zwei Darstellungseinträge in
  `_tools/index.py`), Cluster, Routen (bis auf den einen Satz), `AGENTS.md`,
  `pflege/CONTEXT.md`, `_meta/schema.md`. Keine neue Cluster-Struktur
  „Methoden“, keine Neubewertung von LangGraph.
- **Nicht behauptet:** ein Wirksamkeits- oder Qualitätsvorsprung von ICM; die
  Übertragbarkeit der Praktikerbeobachtungen auf andere Modelle, Teams oder
  parallele Workflows; eine Automatisierungs- oder Sicherheitsgarantie durch
  Dateistruktur. Die bestehende Aussage in Konzept 14 und im LangGraph-Claim,
  dass ICM eine Methode ist, wird nur durch die eigene Notiz belegt.
- **Offen für später:** unabhängige kontrollierte Studien zu ICM, Vergleich
  über Modellfamilien, messbare Effekte von Kontext-Schichtung auf
  Ausgabequalität. Die konkrete Anwendung von ICM in diesem Workspace bleibt
  Selbstbeschreibung des Bundles und wird in der Konzeptnotiz nur als
  Einordnung, nicht als Beleg der Wirksamkeit genannt.
- **Quellenwahl:** nur eine neue Quelle (`icm-paper`, Preprint). Kein weiterer
  Web-Beleg, kein Blog, keine Sekundärzusammenfassung.

## 7. Aufwand und Risiko

- **Umfang:** 1 Rohauszug, 1 Quellennotiz, 4 Claims, 1 Konzept, 5
  Beziehungszeilen, kleine Navigationsänderungen in `CONTEXT.md` und Konzept 14,
  zwei Einträge in `_tools/index.py`; danach Generatorlauf und Neubau beider
  Vorschauen.
- **Risiko:** Gering für den Bestand; die Zahlen in `CONTEXT.md` und die
  Erwartungen in `check.py` müssen nach dem Bau übereinstimmen. Das
  Hauptrisiko ist inhaltliche Überdehnung: Die Quelle ist ein Preprint mit
  selbstberichteten Praktikererfahrungen. Deshalb sind Grenzen- und
  Evidenz-Claim getrennt und alle Claims mit `beleglage: begrenzt` markiert.
- **Prüfung nach Umsetzung:** `python -I _tools/check.py` muss PASS liefern;
  danach visuelle Prüfung beider Vorschauen und Abgleich mit diesem Delta durch
  den getrennten Prüf-Agenten.

## Freigabe

<!-- Diesen Abschnitt füllt ausschließlich die freigebende Person oder ein getrennt benannter Prüf-Agent aus. -->

entscheidung: freigegeben
freigegeben_von: Prüf-Agent `pruefer` (getrennt vom analysierenden Lead)
freigegeben_am: 2026-12-20
anmerkung: Einordnung, Delta und Zählungen tragen (50 veröffentlichte Notizen, 16 Konzepte, 48 Beziehungen); alle 15 angeführten Zitate am 2026-12-20 wörtlich in der HTML-Fassung v2 geprüft. Auflagen: (1) Den Rohauszug unter `design-principles` mit allen fünf Prinzipien aufnehmen, nicht nur mit den drei einzeln aufgeführten Zitaten. (2) Die Abgrenzung zu Konzept 15 nicht als Ausschluss von Delegation lesen: Laut Paper beziehen auch delegierte Subaufgaben ihren Kontext aus derselben Ordnerstruktur; den Unterschied in der dateibasierten, sequenziellen Stufenorchestrierung verankern. (3) Evidenz- und Grenzaussagen als Angaben der Autoren attribuieren und die Zahl der fünf Schichten im Konzept an `icm-stufenvertrag` anbinden. Hinweis: Die geprüfte HTML-Fassung v2 führt ICM und „Agent Architecture“; die arXiv-Metadatenseite nennt abweichend MWP und „Agentic Architecture“ – für Quellennotiz und Rohauszug die HTML-Fassung maßgeblich machen.
