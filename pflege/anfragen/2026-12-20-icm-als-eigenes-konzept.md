---
type: pflege-auftrag
id: 2026-12-20-icm-als-eigenes-konzept
titel: "ICM als eigenes Konzept"
status: eingegangen
erstellt: 2026-12-20
ausloeser: "Nutzerhinweis am 2026-12-20: ICM gehört mit zu den Methoden und sollte als eigenes Konzept im Bestand erwähnt werden."
betroffen: [interpretable-context-methodology]
---
# Pflegeauftrag: ICM als eigenes Konzept

## Auslöser und Beobachtung

ICM wird im Bestand bereits vorausgesetzt und erwähnt, hat aber keinen eigenen
Konzeptknoten: [Claim: LangGraph ist Runtime, nicht Methode](../../claims/langgraph-rolle.md)
nennt ICM als Methode, [Konzept 14](../../concepts/14_graph-orchestrierung.md)
verwendet „Dateibasiert in ICM“ in seiner Tabelle, und
[AGENTS.md](../../AGENTS.md) beschreibt den Aufbau dieses Bundles als ICM. Im
Konzeptkatalog fehlt ICM jedoch; damit ist die Methode, die den Aufbau trägt,
nicht selbst erklärbar und über Index, Routen und Linkgraph nicht als eigener
Knoten auffindbar.

Die Äußerung ist ein Hinweis auf eine Lücke im Bestand, keine bereits geprüfte
Außenaussage. Die inhaltliche Ausarbeitung braucht deshalb eigene Belege aus
der Primärquelle.

## Gewünschte Wirkung

ICM soll als eigenständige Methode im Konzeptregal erklärt und auffindbar sein:
was sie ist, wie man mit ihr arbeitet, wo sie endet und wie belastbar die
Beleglage ist. Dazu gehört ein eigener Konzeptknoten mit Quellen- und
Claim-Bezug, ein Eintrag im kuratierten Beziehungsregister, ein Platz im
ICM-Linkgraphen und in den Visualisierungen sowie ein Hinweis in der Landkarte.

Ausdrücklich nicht: ICM als Gegenpol zu LangGraph inszenieren, eine neue
Cluster-Struktur „Methoden“ einführen, bestehende Konzepte inhaltlich
umbauen oder die Aussagen der Quelle auf andere Modelle oder alle Workflows
übertragen.

## Bekannte betroffene Dateien

- `concepts/16_interpretable-context-methodology.md` (neu)
- `sources/icm-paper.md`, `sources/raw/icm-paper.md` (neu)
- `claims/icm-methode.md`, `claims/icm-stufenvertrag.md`, `claims/icm-grenzen.md`, `claims/icm-evidenz.md` (neu)
- `_meta/beziehungen.md`
- `CONTEXT.md`
- `concepts/14_graph-orchestrierung.md` (nur Verweis auf das neue Konzept)
- `_tools/index.py` (nur Darstellungseinträge für den neuen Knoten)
- generierte Kataloge, Graphen und Vorschauen über die vorgesehenen Werkzeuge

## Grenzen

Eine Quelle (das ICM-Paper von Van Clief und McDermott, arXiv:2603.16021v2)
als Beleggrundlage; keine Ausweitung auf weitere Quellen ohne neuen Vorgang.
Keine Umbenennung oder Neustrukturierung der bestehenden Regale und Cluster.
Die Analyse wird von einem getrennt benannten Prüf-Agenten freigegeben; der
analysierende Lead darf nicht selbst freigeben. Umgesetzt wird ausschließlich
das freigegebene Delta.
