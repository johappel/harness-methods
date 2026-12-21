---
type: pflege-analyse
id: 2026-12-20-llm-wiki-als-konzept-aufnehmen
status: vorschlag
analysiert: 2026-12-20
auftrag: "../../anfragen/2026-12-20-llm-wiki-als-konzept-aufnehmen.md"
---
# Pflegeanalyse: LLM-Wiki als Konzept aufnehmen

## 1. Einordnung

**Neuaufnahme eines eigenständigen Konzepts.** Der Pilotauftrag
[20261220-llm-wiki-abgleich](../../../_pilot/Auftraege/20261220-llm-wiki-abgleich/auftrag.md)
hat Andrej Karpathys Idea File „LLM Wiki“ vom April 2026 ausgewertet:
[Abgleich](../../../_pilot/Auftraege/20261220-llm-wiki-abgleich/02_bearbeiten/output/llm-wiki-abgleich.md).
Das Muster beschreibt eine dauerhaft vom LLM gepflegte Markdown-Wissensbasis
zwischen unveränderlichen Rohquellen und Abfragen. Es ist kein Werkzeug und
nicht nur eine Illustrierung von
[04 Repository als Gedächtnis](../../../concepts/04_repo-als-gedaechtnis.md):
Es macht das schrittweise Verdichten mehrerer Quellen zu einer verlinkten
Wissensschicht und deren laufende Pflege (Ingest, Query, Lint) zum Kern. Es ist
ebenso wenig ein Ersatz für
[16 Interpretable Context Methodology](../../../concepts/16_interpretable-context-methodology.md),
die Arbeitsfolgen orchestriert. Die Aufnahme ist als Konzept sinnvoll, weil die
Idee sonst nur als ein Vergleich in einer Pilotdatei steckt und im Bestand
weder auffindbar noch mit seinen Grenzen belegt wäre.

Vorgeschlagen wird: Nummer **17**, ID `llm-wiki`, Cluster `arbeitsweise`,
`reife: aufkommend`, `beleglage: begrenzt`. „Aufkommend“ trägt die breite
Diskussion und die vorliegende Primärquelle; „begrenzt“ trägt die Tatsache,
dass nur ein selbstveröffentlichtes Idea File vorliegt. Ein neues Cluster wird
nicht eingeführt.

## 2. Strukturelle Nachbarschaft (ICM-Linkgraph)

Der Graph enthält keinen Knoten `llm-wiki` und keine Quelle oder Claims dazu;
der Pilot liegt bewusst außerhalb des Graphen. Die einschlägigen vorhandenen
Knoten sind:

- [03 Kontext-Kuratierung](../../../concepts/03_kontext-kuratierung.md):
  Index-first, ausgewählte Seiten und kleine Kontexte statt Rohdumping.
- [04 Repository als Gedächtnis](../../../concepts/04_repo-als-gedaechtnis.md):
  versionierte Dateien als dauerhaftes, navigierbares Gedächtnis.
- [08 Ausführbare Prüfungen](../../../concepts/08_ausfuehrbare-pruefungen.md):
  unabhängige Fertig-/Nicht-fertig-Signale statt bloßer Modellplausibilität.
- [11 Menschliche Verantwortung](../../../concepts/11_menschliche-verantwortung.md):
  Prüfung, Freigabe und Eigentümerschaft durch Menschen.
- [16 Interpretable Context Methodology](../../../concepts/16_interpretable-context-methodology.md):
  Stufen, Verträge und prüfbare Zwischenstände für wiederholbare Agentenarbeit.

Die neue Konzeptnotiz verlinkt auf diese Konzepte, auf die neuen Claims und die
neue Quelle. Ergänzend werden die Navigationslisten in 03, 04 und 16 um einen
Link auf 17 erweitert; inhaltliche Aussagen dieser Notizen bleiben unverändert.
Nach Freigabe und Anwendung wird der ICM-Linkgraph mit den vorgesehenen
Werkzeugen neu gebaut; der neue Knoten ist dann nicht isoliert.

## 3. Inhaltliche Nachbarschaft (kuratierte Sinnebene)

Das Register hat 48 Zeilen; keine nennt LLM-Wiki. Einschlägige bestehende
Zeilen sind:

| Von | Typ | Nach | Warum |
|---|---|---|---|
| interpretable-context-methodology | baut_auf | kontext-kuratierung | ICM schneidet den Kontext je Stufe über Stufenverträge zu und trennt stabiles Referenzmaterial von Arbeitsartefakten; ohne diese Kuratierung tragen die Ordner keine Orientierung. |
| interpretable-context-methodology | baut_auf | repo-als-gedaechtnis | Ordner, Markdown-Dateien und versionierbare Zwischenstände sind bei ICM Zustand und Übergabe; das Repository ist sein Orchestrierungsmedium. |
| repo-als-gedaechtnis | verstaerkt | kontext-kuratierung | Kurze Einstiegskarten, benannte Pfade und versionierte Pläne machen das selektive Laden erst effizient. |
| kontext-kuratierung | spannt | repo-als-gedaechtnis | Mehr versioniertes Wissen ist nicht automatisch besserer Kontext: Auswahl, Aktualität und Auffindbarkeit müssen gegen Überladung ausbalanciert werden. |
| ausfuehrbare-pruefungen | bedacht_in | interpretable-context-methodology | Auch eine Stufenfolge braucht ein belastbares Fertig-/Nicht-fertig-Signal; lokale Skripte können mechanische Prüfungen übernehmen, menschliche Sichtprüfung allein trägt nicht alle Abnahmekriterien. |
| menschliche-verantwortung | bedacht_in | interpretable-context-methodology | ICM macht jeden Stufenoutput zur les- und bearbeitbaren Datei und setzt Prüfung an den Stufengrenzen voraus; Verantwortung ist Teil der Methode, nicht Nacharbeit. |

Keine bestehende Zeile wird geändert oder gelöscht. Die sechs neuen Zeilen in
Abschnitt 5 tragen die Besonderheiten von LLM-Wiki: Bindung an kuratierte
Quellen und Repository-Gedächtnis, Grenzen gegenüber Modell-Lint,
Schreibzuständigkeit und Freigabe sowie die Abgrenzung von ICM.

## 4. Vorgeschlagenes Delta

| Datei | Aktion | Inhalt / Bezug |
|---|---|---|
| `sources/raw/llm-wiki.md` | neu | Gekürzter, wörtlicher Auszug aus dem GitHub-Gist „LLM Wiki“ (Commit `ac46de1ad27f92b28ac95459c782c07f6b8c964a`), abgerufen am 2026-12-20. Anker: `kernidee`, `architektur`, `operationen`, `index-und-log`, `grenzen`. Hervorhebungen und Links entfernt, Wortlaut beibehalten. |
| `sources/llm-wiki.md` | neu | Quellennotiz, Key `llm-wiki`: Andrej Karpathy, „LLM Wiki – A pattern for building personal knowledge bases using LLMs“ (GitHub Gist, April 2026); `quelle_typ: erfahrungsbericht`, `datum: 2026-04`, `abgerufen: 2026-12-20`. Was die Quelle ist, Kernaussagen mit Ankern, Grenzen als selbstveröffentlichtes Idea File ohne Evaluation, Verweise auf 17, 03, 04, 08, 11 und 16. |
| `claims/llm-wiki-kernidee.md` | neu | Claim: LLM-Wiki baut aus unveränderlichen Rohquellen schrittweise ein persistentes, verlinktes Markdown-Wiki auf und hält es aktuell, statt Wissen bei jeder Frage neu aus Rohdokumenten zu synthetisieren. Belege aus `kernidee`; `beleglage: begrenzt`. |
| `claims/llm-wiki-schichten.md` | neu | Claim: LLM-Wiki trennt unveränderliche Raw sources, eine vom LLM geschriebene und gepflegte Wiki-Schicht und ein Schema, das Struktur, Konventionen und Abläufe festhält. Belege aus `architektur`; `beleglage: begrenzt`. |
| `claims/llm-wiki-betrieb.md` | neu | Claim: LLM-Wiki beschreibt Ingest, Query und Lint als wiederkehrende Operationen; `index.md` katalogisiert inhaltlich, `log.md` protokolliert chronologisch, und gute Antworten können als neue Wiki-Seiten zurückfließen. Belege aus `operationen`, `index-und-log`; `beleglage: begrenzt`. |
| `claims/llm-wiki-grenzen.md` | neu | Claim: Die Primärquelle ist ein absichtlich abstraktes Idea File; sie belegt keine kontrollierte Evaluation und ihre Aussagen zu geringem Wartungsaufwand und Index-first-Eignung sind Erfahrungsbehauptungen des Autors. Belege aus `grenzen` und `index-und-log`; `beleglage: begrenzt`. |
| `concepts/17_llm-wiki.md` | neu | Konzept nach Vorlage: ID `llm-wiki`, Nummer 17, Cluster `arbeitsweise`, `reife: aufkommend`, `beleglage: begrenzt`, `quellen: [llm-wiki]`. Kernidee, drei Schichten, Ingest/Query/Lint, Index und Log, Einordnung gegenüber ICM und Repository sowie Grenzen: kein Ersatz für ausführbare Prüfungen oder menschliche Freigabe, nur ein Idea File als Beleg. Verweist auf die vier Claims und die verwandten Konzepte. |
| `_meta/beziehungen.md` | ändern | Die sechs Zeilen aus Abschnitt 5 unter `## Beziehungen` anhängen; sonst unverändert. |
| `CONTEXT.md` | ändern | „16 Konzepte“ → „17 Konzepte“, „48 typisierte, begründete Beziehungen“ → „54 typisierte, begründete Beziehungen“. In der Route „Team einführen“ beim ICM-Satz ergänzen: Für ein dauerhaft vom LLM gepflegtes Wissenswiki ergänzend `concepts/17_llm-wiki.md` lesen. Keine neue Route, keine Umstrukturierung. |
| `concepts/03_kontext-kuratierung.md`, `concepts/04_repo-als-gedaechtnis.md`, `concepts/16_interpretable-context-methodology.md` | ändern | Jeweils nur die Liste „Verwandte Konzepte“ um einen Link auf 17 ergänzen. Kein Fließtext- oder Frontmatter-Wechsel. |
| `_tools/index.py` | ändern | Nur Darstellungseinträge für den neuen Registerknoten ergänzen: `NODE_LABELS["llm-wiki"] = ["LLM-Wiki"]`; `NODE_CENTERS["llm-wiki"]` auf einen freien Platz im Cluster `arbeitsweise` setzen (z. B. `(1020, 410)`) und in der Vorschau auf Überlappung prüfen. Keine Layout- oder Logikänderung. |
| `_meta/graph.jsonl`, `_meta/viz.html`, `_meta/beziehungen.html`, `_meta/beziehungen.svg`, `concepts/_index.md`, `claims/_index.md`, `sources/_index.md` | neu erzeugt | Ausschließlich mit `python -I _tools/links.py --skip sources --skip claims --skip _meta --skip pflege --graph _meta/graph.jsonl`, `python -I _tools/viz.py _meta/graph.jsonl -o _meta/viz.html` und `python -I _tools/index.py` neu bauen. Nicht von Hand bearbeiten. |
| `_meta/check.md` | neu erzeugt | Mit `python -I _tools/check.py`; muss mit `pass` beginnen. Erwartet nach Anwendung: 56 veröffentlichte Notizen, 17 Konzeptknoten, 54 typisierte Beziehungen. |
| `pflege/02_anwenden/output/2026-12-20-llm-wiki-als-konzept-aufnehmen.md`, `log.md` | neu bzw. ändern | Ergebnisbericht nach Vorlage und Logeintrag, erst nach bestandener Prüfung und dokumentierter Nachkontrolle. |

### Präzisierung der Konzeptabsicht

- **Kurz gesagt:** LLM-Wiki ist ein Muster, in dem ein LLM aus unveränderlichen
  Rohquellen auf Basis eines Schemas ein persistentes, verlinktes
  Markdown-Wissen aufbaut und laufend pflegt, statt jede Frage neu aus
  Rohdokumenten zu synthetisieren.
- **Worum es geht:** Drei Schichten (Raw sources, Wiki, Schema), drei
  wiederkehrende Operationen (Ingest, Query, Lint), `index.md` und `log.md`.
  Der Mensch kuratiert Quellen und Fragen; das LLM schreibt und pflegt die
  Wiki-Schicht.
- **So setzt man es um:** Quellen in unveränderliche Rohsammlung geben; vom
  LLM Zusammenfassungen schreiben, Entitäts- und Themenseiten aktualisieren,
  Index und Log fortschreiben lassen; Abfragen mit Belegen beantworten und gute
  Antworten zurück ins Wiki legen; regelmäßig auf Widersprüche, veraltete
  Aussagen, verwaiste Seiten und Lücken linten lassen.
- **Wo es endet:** Ein einzelnes selbstveröffentlichtes Idea File, keine
  Implementierung, keine kontrollierte Evaluation. „Lint“ ist eine
  Modellprüfung, kein ausführbares Gate; die Schreibzuständigkeit des LLM
  ersetzt keine menschliche Freigabe. Der Ansatz gilt hier nur für Karpathys
  Verwendung des Begriffs.

## 5. Beziehungsdelta

| Von | Typ | Nach | Warum |
|---|---|---|---|
| llm-wiki | baut_auf | kontext-kuratierung | LLM-Wiki setzt kuratierte Rohquellen, einen Index und ausgewählte Seiten voraus und ist selbst ein Muster wiederkehrender Wissens-Kuratierung. |
| llm-wiki | baut_auf | repo-als-gedaechtnis | Das persistente Wiki lebt von versionierten Markdown-Dateien und ist ein spezielles Repository-Gedächtnis. |
| ausfuehrbare-pruefungen | bedacht_in | llm-wiki | LLM-Lint ist eine Modellprüfung; wo Genauigkeit zählt, braucht auch ein LLM-Wiki unabhängige reproduzierbare Fertig-/Nicht-fertig-Signale. |
| menschliche-verantwortung | bedacht_in | llm-wiki | Der Mensch kuratiert Quellen und trägt Verantwortung; die Schreibzuständigkeit des LLM ersetzt keine Prüfung und Freigabe. |
| deterministische-leitplanken | bedacht_in | llm-wiki | Ein schreibender Wiki-Agent braucht Grenzen, Rechte und Schutzregeln; ein Schema allein erzwingt sie nicht. |
| interpretable-context-methodology | spannt | llm-wiki | ICM orchestriert Arbeit in nummerierten Stufen mit expliziten Prüfgrenzen; LLM-Wiki akkumuliert Wissen in einer vom LLM gepflegten Schicht. Als ergänzende Wissensschicht kombinierbar, trägt es allein keine Stufenverträge. |

## 6. Nicht ändern / offen

- Kein neues Cluster, keine Änderung der 16 bestehenden Konzepte außer den
  genannten Zählern und Navigationslinks.
- Keine Aussage, dass LLM-Wiki schneller, günstiger oder richtiger arbeitet:
  Dafür fehlt eine kontrollierte Evaluation. Die Primärquelle ist ein
  Erfahrungsbericht ihres Autors.
- Andere Begriffsverwendungen von „LLM-Wiki“ und eine Literaturübersicht bleiben
  offen; die Aufnahme gilt für Karpathys Idea File.
- Implementiert wird nichts im Pilot. Insbesondere wird keine neue Wiki-Struktur
  neben `_pilot/` gebaut und kein Pilot-Ablauf umgestellt.

## 7. Aufwand und Risiko

Sechs neue Wissensdateien (eine Quelle samt Rohauszug, vier Claims, ein Konzept)
und sechs Beziehungszeilen; dazu Katalog-, Graph- und Darstellungsänderungen.
Das Risiko liegt vor allem in der schwachen Beleglage: Formulierungen müssen
Art und Grenze der Quelle tragen („Idea File“, „laut Autor“), sonst wertet der
Bestand eine Erfahrung als geprüfte Wirkung auf. Deshalb `beleglage: begrenzt`
und `reife: aufkommend`. Die Anwendung ist mechanisch prüfbar; die
inhaltliche Freigabe bleibt eine redaktionelle Entscheidung.

## Übergabe

Der aktuelle Entscheidungsstand steht im
[Entscheidungsblatt](../../entscheidungen/2026-12-20-llm-wiki-als-konzept-aufnehmen.md).
Dieses Dokument ist der vorgeschlagene Prüfstand; die Freigabe wird nicht mehr
in der Analyse eingetragen.
