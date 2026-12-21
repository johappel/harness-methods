---
type: pflege-analyse
id: <id>
status: vorschlag
analysiert: YYYY-MM-DD
auftrag: "../../anfragen/<id>.md"
---
# Pflegeanalyse: <Titel>

## 1. Einordnung

<Neuaufnahme, Änderung, Quellenwechsel, Werkzeug/Skill – und warum.>

## 2. Strukturelle Nachbarschaft (ICM-Linkgraph)

<Direkte Nachbarn aus graph.jsonl; welche Links sind Navigation, welche zeigen
auf betroffene Konzepte, Claims oder Quellen?>

## 3. Inhaltliche Nachbarschaft (kuratierte Sinnebene)

<Betroffene Zeilen aus beziehungen.md: Von, Typ, Nach, Warum. Auch Gegenrichtung
und Querschnittsanliegen prüfen.>

## 4. Vorgeschlagenes Delta

| Datei | Aktion | Inhalt / Bezug |
|---|---|---|
| `<Pfad>` | neu / ändern | <präzise Beschreibung> |

## 5. Beziehungsdelta

| Von | Typ | Nach | Warum |
|---|---|---|---|
| `<id>` | baut_auf / bedacht_in / verstaerkt / spannt | `<id>` | <Begründung> |

## 6. Nicht ändern / offen

- <was bewusst bleibt>
- <offene Frage, die nur ein Mensch oder eine neue Quelle beantwortet>

## 7. Aufwand und Risiko

<Erwarteter Umfang, betroffene Leserouten, Prüfrisiken.>

## Übergabe

Der aktuelle Entscheidungsstand dieses Vorschlags steht im Entscheidungsblatt
`../../entscheidungen/<id>.md`. Die Analyse ist die angebotene Fassung; ihre
Freigabe wird nicht mehr in diesem Dokument eingetragen.
