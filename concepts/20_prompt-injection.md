---
type: concept
id: prompt-injection
titel: "20 Prompt Injection – Fremden Inhalt nicht handeln lassen"
cluster: qualitaet
reife: aufkommend
beleglage: begrenzt
status: aktuell
aktualisiert: 2026-12-22
quellen: [willison-lethal-trifecta, owasp-agent-security, owasp-mcp-security]
---
# 20 Prompt Injection – Fremden Inhalt nicht handeln lassen

> **Kurz gesagt:** Was ein Agent liest, kann ihn steuern. Deshalb begrenzt man, was er danach tun kann, statt auf das Erkennen von Angriffen zu vertrauen.

## Worum es geht

Webseiten, E-Mails, Issues und Tool-Ausgaben landen im selben Kontext wie der Auftrag. Kritisch wird es, wenn ein Agent private Daten lesen, fremde Inhalte sehen und nach außen senden kann ([Claim](../claims/injection-lethal-trifecta.md)). Eine verlässliche Verhinderung ist nicht bekannt ([Claim](../claims/injection-keine-verlaessliche-abwehr.md)). Das ist etwas anderes als unsicherer generierter Code.

## So setzt man es um

**Vom Werkzeug erzwungen:**

1. Die Dreierkombination auftrennen, meist durch Sperren des Außenkanals.
2. Nur nötige Werkzeuge gewähren; Hooks bei Fehlern sperren lassen ([Claim](../claims/agent-rechte-und-hooks.md)).
3. Bei MCP: Tool-Definitionen per Hash festschreiben, lokale Server isolieren, nicht automatisch freigeben ([Claim](../claims/mcp-schutzmassnahmen.md)).

**Arbeitsweise ohne Garantie:**

4. Jede Tool-Ausgabe als unvertrauenswürdig behandeln, auch von geprüften Servern.
5. Vor riskanten Aktionen die vollständigen Parameter ansehen und freigeben.
6. Bekannte Angriffsfälle als Regressionstest festhalten.

## Wo es endet

Diese Guards begrenzen den Schaden, sie verhindern die Injection nicht. Ein Hook sieht nur, was durch ihn läuft; über mehrere Aufrufe verteilter Abfluss ist schwer zu erkennen. Die Belege sind Empfehlungen und eine Einschätzung, keine Wirksamkeitsstudien.

## Belege und Verbindungen

- [Claim: Dreierkombination](../claims/injection-lethal-trifecta.md) · [Claim: keine verlässliche Abwehr](../claims/injection-keine-verlaessliche-abwehr.md) · [Claim: Rechte und Hooks](../claims/agent-rechte-und-hooks.md) · [Claim: MCP](../claims/mcp-schutzmassnahmen.md)
- [Quelle: Simon Willison](../sources/willison-lethal-trifecta.md) · [Quelle: OWASP](../sources/owasp-agent-security.md) · [Quelle: OWASP](../sources/owasp-mcp-security.md)
- [09 Deterministische Leitplanken](09_deterministische-leitplanken.md) · [10 Sicherheit](10_sicherheit-als-pflichtpruefung.md) · [07 Autonomiestufen](07_autonomiestufen.md) · [03 Kontext-Kuratierung](03_kontext-kuratierung.md)
