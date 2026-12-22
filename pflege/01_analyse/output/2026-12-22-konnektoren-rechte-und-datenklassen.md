---
type: pflege-analyse
id: 2026-12-22-konnektoren-rechte-und-datenklassen
status: vorschlag
analysiert: 2026-12-22
auftrag: "../../anfragen/2026-12-22-konnektoren-rechte-und-datenklassen.md"
---
# Pflegeanalyse: Konnektoren, Rechte und Datenklassen

## 1. Einordnung

Neuaufnahme. Zwei Ideen tragen ein eigenes Konzept: Ein Konnektor gibt dem Agenten Rechte an fremden Systemen; die Datenklasse entscheidet vorab, ob Information überhaupt hinein darf. Das Gedächtnis außerhalb des Repos ist eine Ergänzung zu 04. ICM (16) bleibt das Ablaufgerüst, erzwingt aber keine Rechte.

## 2. Strukturelle Nachbarschaft (ICM-Linkgraph)

Aus den Notizlinks: 16 verweist auf 03, 04, 08, 09, 11; 20 auf 03, 07, 09, 10. `graph.jsonl` wurde nicht zusätzlich ausgewertet.

## 3. Inhaltliche Nachbarschaft (kuratierte Sinnebene)

`autonomiestufen` baut_auf `deterministische-leitplanken`; `prompt-injection` wird bedacht_in `autonomiestufen` und `kontext-kuratierung`; `interpretable-context-methodology` baut_auf `repo-als-gedaechtnis`.

## Geprüfte Quellen (gelesen am 2026-12-22, noch nicht im Bestand)

| Quelle | Belegte Stelle (wörtlich) | Grenze |
|---|---|---|
| [MCP Authorization, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) | „MCP clients SHOULD follow the principle of least privilege by requesting only the scopes necessary for their intended operations.“ / „MCP servers MUST NOT accept or transit any other tokens.“ | Protokollregel, kein Nachweis der Umsetzung. Eine eigene Agenten-Identität ist auf den gelesenen Seiten nicht definiert; die Seite „Security Considerations“ wurde nicht gelesen. |
| [Anthropic: Trustworthy agents in practice, 2026-04-09](https://www.anthropic.com/research/trustworthy-agents) | „can configure permissions (e.g., always allow, needs approval, block) for each action Claude takes.“ / „still require approval before sending someone an invitation.“ | Anbieterquelle über das eigene Produkt. |
| [LfDI MV: KI-Leitfaden, Juli 2026](https://www.datenschutz-mv.de/static/DS/Dateien/Publikationen/Broschueren/KI_Leitfaden_LfDI%20MV_07_2026.pdf) | „Ein zu freizügiger Umgang mit Zugriffsrechten oder ein gänzlich freier Zugang zu den Daten der Organisation stellt ein kaum beherrschbares Sicherheitsrisiko dar.“ / „Zweckmäßigkeit, Datenminimierung und Vertraulichkeit“ müssen beachtet werden. | Eine Landesbehörde; laut Titelblatt für KI mit beschränktem oder minimalem Risiko; keine Rechtsberatung. Fußzeilen im Anhang nennen 06/2026, das Impressum Juli 2026. |

Eine Quelle für ein **Schema von Datenklassen** wurde nicht gefunden. Belegt sind Datenminimierung, Vertraulichkeit und begrenzte Zugriffsrechte. Konkrete Klassen (öffentlich, intern, personenbezogen, vertraulich) wären eigener Vorschlag und werden so gekennzeichnet.

## 4. Vorgeschlagenes Delta

| Datei | Aktion | Inhalt / Bezug |
|---|---|---|
| `sources/`, `sources/raw/` | neu | drei Quellen oben, mit Datum und Grenzen |
| `claims/` | neu | je belegte Aussage eine geprüfte Notiz |
| `concepts/22_konnektoren-und-rechte.md` | neu | Lese- und Schreibrechte, enge Scopes, Entwurf statt Versand (Freigabe je Aktion nach außen), Grenzen |
| `concepts/23_datenklassen.md` | neu | vor dem Anbinden klären, welche Daten hinein dürfen; Klassen als Vorschlag markiert |
| `concepts/04_repo-als-gedaechtnis.md` | ändern | Gedächtnis außerhalb des Repos: Herkunft und Datum je Aussage, Original bleibt im Quellsystem (Praxisvorschlag ohne eigene Quelle) |
| `concepts/16_interpretable-context-methodology.md` | ändern | Grenze: Ordner erzwingen keine Rechte; Verweis auf 22 |
| `CONTEXT.md` | ändern | 22 und 23 in „Team einführen“ und „Risiken prüfen“ |
| `_meta/beziehungen.md` | ändern | Zeilen unten |

## 5. Beziehungsdelta

| Von | Typ | Nach | Warum |
|---|---|---|---|
| `konnektoren-und-rechte` | baut_auf | `deterministische-leitplanken` | Rechte und Freigaben müssen vom Werkzeug durchgesetzt werden. |
| `konnektoren-und-rechte` | bedacht_in | `autonomiestufen` | Schreibrechte bestimmen, welche Autonomie vertretbar ist. |
| `prompt-injection` | bedacht_in | `konnektoren-und-rechte` | Ein Postfach-Konnektor bringt fremde Inhalte und Außenkanal zusammen. |
| `datenklassen` | bedacht_in | `konnektoren-und-rechte` | Die Datenklasse entscheidet, was angebunden werden darf. |
| `datenklassen` | bedacht_in | `kontext-kuratierung` | Geladener Kontext ist Datenverarbeitung. |
| `menschliche-verantwortung` | bedacht_in | `konnektoren-und-rechte` | Handeln nach außen braucht eine verantwortliche Person. |

## 6. Nicht ändern / offen

- Ambient Agents (ereignisgesteuerte Agenten): nicht aufnehmen, bis Bedarf besteht.
- Offen: eigene Agenten-Identität; belegtes Klassenschema.

## 7. Aufwand und Risiko

Drei Quellen, zwei neue Konzepte, drei geänderte Dateien plus Claims und Register. Risiko: Beleglage „begrenzt“; Datenschutzaussagen dürfen nicht als Rechtsrat gelesen werden.

## Übergabe

Der aktuelle Entscheidungsstand steht im Entscheidungsblatt `../../entscheidungen/2026-12-22-konnektoren-rechte-und-datenklassen.md`.
