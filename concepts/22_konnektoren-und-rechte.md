---
type: concept
id: konnektoren-und-rechte
titel: "22 Konnektoren und Rechte – Entwurf statt Versand"
cluster: arbeitsweise
reife: aufkommend
beleglage: begrenzt
status: aktuell
aktualisiert: 2026-12-22
quellen: [mcp-authorization, anthropic-trustworthy-agents]
---
# 22 Konnektoren und Rechte – Entwurf statt Versand

> **Kurz gesagt:** Ein Konnektor gibt dem Agenten Rechte an Mail, Kalender, Laufwerk oder Kundensystem. Lesen und Schreiben werden getrennt vergeben; was nach außen geht, gibt ein Mensch frei.

## Worum es geht

Was im Code der Merge ist, ist in der Organisation jede Handlung nach außen: Mail, Einladung, Angebot, Veröffentlichung. Bei MCP handelt der Client im Namen eines Ressourceninhabers und soll nur nötige Rechte anfordern ([Claim](../claims/mcp-enge-scopes.md)). Ein Konnektor ist damit keine Wissensquelle allein, sondern auch eine Handlungsmöglichkeit.

## So setzt man es um

1. Je Konnektor festhalten, mit wessen Konto er handelt und was er lesen und schreiben darf.
2. Mit Leserechten beginnen; Schreib- und Senderechte einzeln begründen.
3. Aktionen nach außen freigabepflichtig machen oder sperren, wo das Werkzeug das kann ([Claim](../claims/freigabe-je-aktion.md)). Sonst den Agenten nur Entwürfe anlegen lassen und kein Senderecht geben.
4. Praxis ohne Garantie: Vor der Freigabe Empfänger, Text und Beträge vollständig ansehen.

## Wo es endet

Eine Anweisung „nur Entwürfe“ erzwingt nichts; verlässlich ist nur ein fehlendes Recht oder eine vom Werkzeug erzwungene Freigabe. Postfächer bringen fremde Inhalte und Außenkanal zusammen ([20 Prompt Injection](20_prompt-injection.md)). Eine eigene Identität für Agenten ist in der gelesenen MCP-Seite nicht definiert. Die Belege sind Spezifikation und Anbieterbeschreibung.

## Belege und Verbindungen

- [Claim: enge Scopes](../claims/mcp-enge-scopes.md) · [Claim: Freigabe je Aktion](../claims/freigabe-je-aktion.md)
- [Quelle: MCP](../sources/mcp-authorization.md) · [Quelle: Anthropic](../sources/anthropic-trustworthy-agents.md)
- Verwandte Konzepte: [07 Autonomiestufen](07_autonomiestufen.md) · [09 Leitplanken](09_deterministische-leitplanken.md) · [11 Verantwortung](11_menschliche-verantwortung.md) · [20 Prompt Injection](20_prompt-injection.md) · [23 Datenklassen](23_datenklassen.md)
