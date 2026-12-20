---
type: concept
id: architektur-invarianten
titel: "06 Architektur-Invarianten – Grenzen mechanisch prüfen"
cluster: arbeitsweise
reife: aufkommend
beleglage: begrenzt
status: aktuell
aktualisiert: 2026-12-20
quellen: [openai-harness, claude-code]
---
# 06 Architektur-Invarianten – Grenzen mechanisch prüfen

> **Kurz gesagt:** Gute Grenzen und unverhandelbare Regeln werden mechanisch
> geprüft – nicht in langen Prompt-Texten erhofft.

## Worum es geht

Agenten übernehmen vorhandene Muster, auch schlechte. OpenAI beschreibt deshalb
Architektur als frühe Voraussetzung für schnelles, agentisches Arbeiten:
Domänen und Schichten mit erlaubten Abhängigkeitsrichtungen, explizite
Schnittstellen und mechanische Prüfungen. Das Leitmotiv lautet: Invarianten
durchsetzen, nicht Implementierungen vorschreiben
([Quelle](../sources/openai-harness.md#kernaussagen)). So bleibt lokale
Entscheidungsfreiheit, während die Grenzen stabil bleiben, die ein wachsendes
System braucht.

## So setzt man es um

1. **Grenzen sichtbar machen:** Domänen, Schichten, erlaubte Abhängigkeiten und
   öffentliche Schnittstellen in einer Architekturkarte und in Entscheidungen
   festhalten.
2. **Regeln ausführbar machen:** Eigene Linter, strukturelle Tests und
   CI-Prüfungen setzen Abhängigkeitsregeln, Namenskonventionen, Logging oder
   Dateigrößen durch. Gute Fehlermeldungen nennen die Reparatur.
3. **Nur Wertvolles erzwingen:** Regeln, die nur Geschmack sind, kosten
   Anpassungsfähigkeit. Harte Grenzen dort ziehen, wo Fehler teuer, Sicherheit
   kritisch oder Drift wahrscheinlich ist.
4. **Drift regelmäßig suchen:** Wiederkehrende kleine Aufräumaufgaben finden
   Abweichungen und schlagen gezielte Änderungen vor, statt Technikschulden
   anwachsen zu lassen.

## Wo es endet

Zu viele oder falsche Regeln blockieren gute Lösungen und machen das System
unflexibel. Die konkrete Schichtenordnung im Harness-Bericht ist eine
Einzelfallentscheidung, kein universaler Bauplan
([Claim](../claims/harness-einzelfall.md)). Linter und strukturelle Tests sind
selbst Code, der gepflegt und geprüft werden muss. Architektur bleibt eine
Abwägung, keine einmalig generierte Wahrheit.

## Belege und Verbindungen

- [Claim: OpenAI-Harness-Bericht als Einzelfall](../claims/harness-einzelfall.md)
- [Quelle: OpenAI Harness Engineering](../sources/openai-harness.md) · [Claude Code Best Practices](../sources/claude-code.md)
- [04 Repository als Gedächtnis](04_repo-als-gedaechtnis.md) · [08 Ausführbare Prüfungen](08_ausfuehrbare-pruefungen.md) · [09 Deterministische Leitplanken](09_deterministische-leitplanken.md) · [12 Pflege durch Reparatur](12_pflege-durch-reparatur.md)
