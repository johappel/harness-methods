---
type: pflege-analyse
id: 2026-12-22-luecken-mit-guards-injection-evals-mcp-review
status: vorschlag
analysiert: 2026-12-22
auftrag: "../../anfragen/2026-12-22-luecken-mit-guards-injection-evals-mcp-review.md"
---
# Pflegeanalyse: Lücken mit Guards: Injection, Evals, MCP, Review

## 1. Einordnung

Neuaufnahme. Zwei Ideen tragen ein eigenes Konzept (Prompt Injection, Evals). Die übrigen sind Ergänzungen bestehender Konzepte oder bleiben als Lücke offen.

### Lücke → Guard

„Erzwungen“ heißt: ein Werkzeug setzt es durch. „Praxis“ heißt: Arbeitsweise ohne Garantie.

| Lücke / Hype | Erzwungen | Praxis | Grenze | Beleg |
|---|---|---|---|---|
| Prompt Injection | Nie private Daten, fremde Inhalte und Außenkanal zusammen; Egress-Sperre; minimale Rechte; Hooks, die im Zweifel sperren | Freigabe an die exakte Aktion binden | Keine verlässliche Verhinderung bekannt; Hooks sehen nur, was durch sie läuft | Willison, OWASP Agent |
| MCP | Geprüfte Tool-Definitionen per Hash festschreiben; lokale Server in Sandbox; enge Scopes; nie automatisch freigeben | Jede Tool-Ausgabe als unvertrauenswürdig behandeln; Parameter vollständig ansehen | Hash erkennt keine geänderte Serverlogik; Annotationen sind nur Hinweise | OWASP MCP |
| Evals fürs Setup | Regressions-Evals als CI-Gate, je Lauf saubere Umgebung | 20–50 Aufgaben aus echten Fehlern; Ergebnis statt Weg bewerten; Transkripte lesen | Ersetzen weder Produktionsbeobachtung noch menschliches Review | Anthropic Evals |
| Ralph-Loop | Tests, Typprüfung, statische Analyse als Rückdruck; Sandbox; Commit nur bei Grün | Eine Aufgabe je Durchlauf, feste Spec | Laut Urheber nicht für bestehende Codebasen; Token-Kosten. Iterations- und Kostenlimit ist mein Vorschlag, nicht belegt | Huntley, Thoughtworks |
| Hintergrund-Agenten | Kein Merge ohne Prüfungen und Freigabe (vorhanden in 07, 09) | WIP an Review-Kapazität koppeln | Eigener Beleg fehlt | Lücke |
| Review von KI-Code | Pflichtprüfungen vor Review | Kleine Batches; Zweitprüfer-Agent | Eigener Beleg fehlt | Lücke |
| Bestandscode | – | Verhalten vor Umbau per Tests festhalten | Eigener Beleg fehlt | Lücke |
| Kosten / Modellwahl | Budgetgrenze je Lauf | Modell nach Eval-Ergebnis wählen | Eigener Beleg fehlt | Lücke |
| Harness Engineering | Siehe 06, 09 | Siehe 04 | Kein eigenes Konzept nötig: Die Idee ist auf 04, 06, 09 verteilt | Bestand |

Quellen, gelesen am 2026-12-22 (noch nicht im Bestand):

- OWASP Agent: <https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html> (Seite beim Abruf gekürzt)
- OWASP MCP: <https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html>
- Willison, 2025-06-16: <https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/>
- Anthropic Evals, 2026-01-09: <https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents>
- Huntley, 2025-07-14: <https://ghuntley.com/ralph/>
- Thoughtworks Radar, 2026-04-15: <https://www.thoughtworks.com/en-us/radar/techniques/ralph-loop>

Die Angaben stammen aus dem Bericht eines Abruf-Agenten; Stufe 02 prüft den Wortlaut beim Anlegen der Rohauszüge.

## 2. Strukturelle Nachbarschaft (ICM-Linkgraph)

Aus den Notizlinks: 10 verweist auf 07, 08, 09, 11; 09 auf 06, 07, 08, 10, 18. `graph.jsonl` wurde nicht zusätzlich ausgewertet.

## 3. Inhaltliche Nachbarschaft (kuratierte Sinnebene)

`sicherheit-als-pflichtpruefung` wird bedacht in Spec, Architektur, Leitplanken, Autonomie, Prüfungen, Pflege, Schwärmen und Graph-Orchestrierung. `ausfuehrbare-pruefungen` ist Basis für Autonomie, kleine Batches und Pflege.

## 4. Vorgeschlagenes Delta

| Datei | Aktion | Inhalt / Bezug |
|---|---|---|
| `sources/` und `sources/raw/` | neu | sechs Quellen oben, mit Datum und Grenzen |
| `claims/` | neu | je Guard-Aussage eine geprüfte Notiz |
| `concepts/20_prompt-injection.md` | neu | Angriffsweg, Guards (inkl. MCP), Grenzen |
| `concepts/21_agenten-evals.md` | neu | Evals für Modell-, Skill- und Regeländerungen |
| `concepts/08_ausfuehrbare-pruefungen.md` | ändern | Ralph-Loop mit Guards und Grenzen |
| `concepts/10_sicherheit-als-pflichtpruefung.md` | ändern | Verweis auf 20 |
| `CONTEXT.md` | ändern | 20 in „Risiken prüfen“, 21 in „Team einführen“ und „Pflegen“ |
| `_meta/beziehungen.md` | ändern | Zeilen unten |

## 5. Beziehungsdelta

| Von | Typ | Nach | Warum |
|---|---|---|---|
| `prompt-injection` | baut_auf | `deterministische-leitplanken` | Der Schutz hängt an erzwungenen Grenzen, nicht an Anweisungen. |
| `prompt-injection` | bedacht_in | `autonomiestufen` | Die Kombination der Fähigkeiten begrenzt die vertretbare Autonomie. |
| `prompt-injection` | bedacht_in | `kontext-kuratierung` | Jeder geladene Fremdinhalt ist ein möglicher Angriffsweg. |
| `agenten-evals` | baut_auf | `ausfuehrbare-pruefungen` | Evals brauchen ein belastbares Bestehen/Fehlschlagen-Signal. |
| `agenten-evals` | bedacht_in | `skills-as-folders` | Eine Skill-Änderung kann Verhalten unbemerkt verschlechtern. |

## 6. Nicht ändern / offen

- Hintergrund-Agenten, Review, Bestandscode, Kosten/Modellwahl: keine Aufnahme ohne eigene Quelle; eigener Folgefall.
- Keine Tool- oder Modellempfehlung.

## 7. Aufwand und Risiko

Sechs Quellen, zwei neue Konzepte, drei geänderte Dateien plus Claims und Register. Risiko: Anbieterquellen und ein Erfahrungsbericht; Beleglage „begrenzt“.

## Übergabe

Der aktuelle Entscheidungsstand steht im Entscheidungsblatt `../../entscheidungen/2026-12-22-luecken-mit-guards-injection-evals-mcp-review.md`.
