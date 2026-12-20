---
type: concept
id: autonomiestufen
titel: "07 Autonomiestufen – Verantwortung nach Risiko staffeln"
cluster: arbeitsweise
reife: bewaehrt
beleglage: mittel
status: aktuell
aktualisiert: 2026-12-20
quellen: [claude-code, dora-ai-capabilities, stackoverflow-2025, openai-harness]
---
# 07 Autonomiestufen – Verantwortung nach Risiko staffeln

> **Kurz gesagt:** Mehr Autonomie ist kein Selbstzweck. Wähle den geringsten
> Grad, der die Aufgabe erledigt, und passe ihn an Risiko, Umkehrbarkeit,
> Datenzugriff und Prüfbarkeit an.

## Worum es geht

„Autonomie“ reicht von Vervollständigung und Chat über einen überwachten Agenten,
der Dateien ändert und Tests ausführt, bis zu unbeaufsichtigten Hintergrundläufen.
Die Stack-Overflow-Umfrage zeigt eine nüchterne Basis: Viele nutzen KI, aber
selbst unter Agentennutzern sind Zweifel an Genauigkeit und Datenschutz hoch;
eine klare Mehrheit ordnet sich nicht dem „Vibe Coding“ zu
([Quelle](../sources/stackoverflow-2025.md#kernaussagen)). Autonomie ist deshalb
eine abgestufte Betriebsentscheidung, kein Entweder-oder.

## So setzt man es um

1. **Risiko klassifizieren:** Ist die Änderung leicht rückgängig zu machen? Wie
   groß ist der Schaden bei Fehlern? Gibt es sensible Daten, Produktivzugriff,
   Geld- oder Sicherheitsfolgen? Wie gut decken Tests das Verhalten ab?
2. **Niedrige Stufe zuerst:** Bei unsicherem Terrain zuerst Vorschlag oder
   überwachte Bearbeitung in isoliertem Branch/Worktree. Erst mit belastbarer
   Evidenz – Erfolgsquote, wenige Rückläufer, keine Vorfälle – mehr Autonomie
   zulassen.
3. **Umgebung begrenzen:** Keine Produktionszugänge für Agenten; Netzwerk,
   Dateien, Werkzeuge und Ausgaben begrenzen. Ein Agent darf in seiner Sandbox
   autonom sein, ohne die Produktion zu berühren.
4. **Eskalation definieren:** Unklare Anforderung, Sicherheitsfrage, Migration
   oder wiederholt fehlschlagende Prüfung führen zum Menschen. Bei
   Hochrisikoänderungen bleiben Spezifikation, Vier-Augen-Prinzip und Freigabe
   Pflicht.

## Wo es endet

Die Risikoklasse kann falsch eingeschätzt werden; „human in the loop“ verkommt
leicht zum Abnickritual. Zu enge Berechtigungen bremsen legitime Arbeit und
fördern Umgehungen. Die konkreten Mechanismen unterscheiden sich je Werkzeug.
Autonomiestufen ersetzen weder ausführbare Prüfungen noch eine verantwortliche
Person.

## Belege und Verbindungen

- [Claim: Nutzung und Vertrauen](../claims/nutzung-und-vertrauen.md)
- [Quelle: Stack Overflow 2025](../sources/stackoverflow-2025.md) · [Claude Code Best Practices](../sources/claude-code.md) · [OpenAI Harness Engineering](../sources/openai-harness.md) · [DORA Capabilities Model](../sources/dora-ai-capabilities.md)
- [09 Deterministische Leitplanken](09_deterministische-leitplanken.md) · [10 Sicherheit als Pflichtprüfung](10_sicherheit-als-pflichtpruefung.md) · [11 Menschliche Verantwortung](11_menschliche-verantwortung.md) · [08 Ausführbare Prüfungen](08_ausfuehrbare-pruefungen.md)
