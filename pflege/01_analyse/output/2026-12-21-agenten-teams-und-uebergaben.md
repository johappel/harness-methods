---
type: pflege-analyse
id: 2026-12-21-agenten-teams-und-uebergaben
status: vorschlag
analysiert: 2026-12-21
auftrag: "../../anfragen/2026-12-21-agenten-teams-und-uebergaben.md"
---
# Pflegeanalyse: Agenten-Teams und Übergaben

## 1. Einordnung

**Neuaufnahme eines Konzepts ist im Auftrag vorgesehen, die Beleglage trägt sie
aber nicht.** Der Auftrag nennt ein neues Konzept „Agenten-Teams und Übergaben“.
Der Bestand hat zwei verwandte Konzepte: [14 Graph-Orchestrierung](../../../concepts/14_graph-orchestrierung.md)
(Zustand, Verzweigung, Nebenläufigkeit als Runtime-Frage) und
[15 Agenten-Schwärme](../../../concepts/15_agenten-schwaerme.md) (Orchestrator-Worker
mit berichtenden Subagenten). Keines behandelt gleichrangige Agenten, die sich
direkt Nachrichten schicken, oder die Übergabe der Kontrolle von Agent zu Agent.

Die einzige Agentenquelle im Bestand, [Anthropic Multi-Agent](../../../sources/anthropic-multiagent.md),
beschreibt ausschließlich Orchestrator-Worker mit einem Lead-Agenten, der
synchron auf seine Subagenten wartet. Sie enthält keine Aussage zu Peer-Teams
oder Handoffs. Ein Konzept darüber würde deshalb ohne Beleg auskommen müssen.

Das hat zwei Folgen für den Vorschlag:

- `check.py` verlangt für veröffentlichte Konzepte eine nichtleere Liste
  `quellen` und verbietet `status: stub`. Ein Konzept 18 ohne Quelle ließe sich
  also nicht veröffentlichen; ein Platzhalter würde die Prüfung brechen.
- Das Konzept würde Aussagen über Teams treffen, für die der Bestand keinen
  Beleg hat. Das widerspricht der Regel „Keine Fakten erfinden“.

Deshalb schlägt diese Analyse vor, im ersten Schritt nur die Lücke sichtbar zu
machen und das neue Konzept an eine Quelle zu binden. Das weicht vom Auftrag ab
(siehe Abschnitt 6).

## 2. Strukturelle Nachbarschaft (ICM-Linkgraph)

Aus den Dateien der Konzepte 14 und 15 (Verweise im Text und in „Belege und
Verbindungen“); `graph.jsonl` nur für die Richtung geprüft:

- `concepts/15_agenten-schwaerme.md` verlinkt auf die Claims zu Orchestrator-Worker,
  Grenzen, Kosten, Delegationsauftrag, Aufwand, Artefaktübergabe und Synchronität,
  auf die Quelle Anthropic Multi-Agent, auf `_meta/beziehungen.md` und auf die
  Konzepte 03, 08, 09, 10, 11, 14.
- `concepts/14_graph-orchestrierung.md` verlinkt auf den LangGraph-Claim, die
  LangGraph-Quelle und die Konzepte 04, 05, 08, 09, 11, 15, 16.
- Eingehende Navigationskanten auf 15 kommen aus 03 und 14; beide sind nur
  „Verwandte Konzepte“-Verweise bzw. Belegzeilen.

Eine neue Notiz für Teams hätte keine Verlinkung im Bestand. Die tragende
Verbindung läge in 14 und 15, die beide die Grenze ihres Themas bereits benennen.

## 3. Inhaltliche Nachbarschaft (kuratierte Sinnebene)

Zeilen aus `_meta/beziehungen.md`, die 14 und 15 betreffen:

- `graph-orchestrierung` (Von): `baut_auf ausfuehrbare-pruefungen`. Als Nach:
  `kontext-kuratierung bedacht_in`, `deterministische-leitplanken bedacht_in`,
  `sicherheit-als-pflichtpruefung bedacht_in`, `menschliche-verantwortung bedacht_in`.
  Zusätzlich `interpretable-context-methodology spannt graph-orchestrierung`.
- `agenten-schwaerme` (Von): `baut_auf kontext-kuratierung`, `baut_auf ausfuehrbare-pruefungen`.
  Als Nach: `sicherheit-als-pflichtpruefung`, `deterministische-leitplanken`,
  `menschliche-verantwortung` (je `bedacht_in`).

Gegenrichtung: Ein Konzept über Teams würde die Querschnittsthemen aus diesen
Zeilen erben (Leitplanken, Verantwortung, Sicherheit). Das ist eine Überlegung
für einen späteren Schritt, sobald eine Quelle da ist.

Keine Beziehungszeile dieses Vorschlags: Ohne Konzept gibt es keinen Knoten, an
dem eine typisierte Beziehung hängen könnte.

## 4. Vorgeschlagenes Delta

Revision 1, Variante „Lücke sichtbar, Konzept wartet auf Quelle“:

| Datei | Aktion | Inhalt / Bezug |
|---|---|---|
| `concepts/15_agenten-schwaerme.md` | ändern | Im Abschnitt „Wo es endet“ einen Absatz ergänzen: Agenten-Teams mit direkter Peer-Kommunikation und Übergaben von Agent zu Agent (Handoffs) sind in dieser Notiz nicht behandelt; der Bestand enthält dafür keine Quelle. Verweis auf die Pflegeanfrage ist nicht nötig. Frontmatter, Kurz gesagt und Fließtext bleiben unverändert. |
| generierte Dateien | neu gebaut | `_meta/graph.jsonl`, `_meta/viz.html`, `concepts/_index.md`, `sources/_index.md`, `claims/_index.md`, `_meta/beziehungen.html`, `_meta/beziehungen.svg`, `_meta/entscheidungen.md`, `_meta/check.md` über `python -I _tools/index.py` und `check.py`; nicht von Hand bearbeiten. |
| `pflege/02_anwenden/output/2026-12-21-agenten-teams-und-uebergaben.md` | neu | Ergebnisbericht nach Vorlage; `status: umgesetzt` erst nach bestandener Prüfung und Nachkontrolle. |
| `log.md` | ändern | Eintrag für 2026-12-21 anhängen. |

Nicht im Delta, also nicht Teil der Freigabe: neues Konzept `concepts/18_*`,
neue Claims, neue Quelle, neue Beziehungszeilen, Änderungen an 14, an
`claims/orchestrator-worker.md` und an `CONTEXT.md`.

### Entwurf des Absatzes für 15

> Nicht behandelt sind Agenten-Teams, in denen gleichrangige Agenten einander
> direkt Nachrichten schicken und sich Aufgaben aus einer gemeinsamen Liste
> selbst zuweisen, sowie Übergaben, bei denen die Kontrolle von einem Agenten zum
> nächsten wandert. Der Bestand enthält dazu keine Quelle; ob und wann solche
> Muster tragen, ist offen.

Der Entwurf enthält keine Aussage über Wirksamkeit oder Häufigkeit und keinen
Claim. Er beschreibt nur die Grenze des Konzepts und den Stand des Bestands.

## 5. Beziehungsdelta

Keine. Keine bestehende Zeile wird geändert, keine neue angelegt.

## 6. Nicht ändern / offen

- **Abweichung vom Auftrag:** Die Anfrage nennt ein neues Konzept als betroffene
  Datei. Dieser Vorschlag verzichtet darauf, weil Konzept 18 ohne Quelle nicht
  veröffentlicht werden kann und Aussagen über Teams ohne Beleg wären.
- **Nicht ändern:** `claims/orchestrator-worker.md` und alle übrigen Claims,
  Konzept 14, `CONTEXT.md`, `_meta/beziehungen.md`, Templates, Werkzeuge, Regeln.
- **Offen, nur ein Mensch kann es klären:** Welche Quelle soll das Konzept tragen?
  Gesucht wird eine Veröffentlichung, die Peer-Teams oder Handoffs beschreibt und
  den Herkunftsnachweis erlaubt. Die Auswahl und die Beurteilung der Quelle
  bleiben beim Menschen. Auf Wunsch kann ich danach Kandidaten suchen und vorlegen.
- **Folge-Pflegefall nach Quelle:** Mit einer benannten Quelle entsteht ein
  eigener Pflegefall zur Quellenaufnahme (Quelle, Rohauszug, Claims), danach ein
  Delta für Konzept 18 mit Beziehungszeilen.

## 7. Aufwand und Risiko

- **Umfang:** ein Absatz in 15, ein Log-Eintrag, ein Ergebnisbericht, Generatoren
  und Prüfungen.
- **Betroffene Leserouten:** keine Route ändert sich. Die Konzeptübersicht
  bleibt bei 17 Einträgen.
- **Prüfrisiko:** gering. Der Absatz hat keinen Beleg zu prüfen, weil er nur
  die Grenze des Bestands beschreibt.
- **Inhaltliches Risiko:** Der Absatz könnte als Aussage über Agenten-Teams
  gelesen werden. Die Formulierung „der Bestand enthält dazu keine Quelle“
  verhindert das.

## Übergabe

Der aktuelle Entscheidungsstand dieses Vorschlags steht im Entscheidungsblatt
`../../entscheidungen/2026-12-21-agenten-teams-und-uebergaben.md`. Die Analyse ist die
angebotene Fassung; ihre Freigabe wird nicht in diesem Dokument eingetragen.
