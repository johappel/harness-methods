---
type: concept
id: sicherheit-als-pflichtpruefung
titel: "10 Sicherheit als Pflichtprüfung – Generierten Code nicht vertrauen"
cluster: qualitaet
reife: bewaehrt
beleglage: mittel
status: aktuell
aktualisiert: 2026-12-22
quellen: [veracode-2025, claude-code, dora-ai-capabilities]
---
# 10 Sicherheit als Pflichtprüfung – Generierten Code nicht vertrauen

> **Kurz gesagt:** KI-generierter Code ist Code von außen: Er braucht
> Sicherheitsanforderungen, automatisierte Prüfung und menschliche Verantwortung,
> bevor er produktiv läuft.

## Worum es geht

Funktionierender Code ist nicht automatisch sicher. In Veracodes Benchmark
enthielten 45 Prozent der generierten Lösungen Schwachstellen aus der OWASP
Top 10; syntaktische Fortschritte gingen nicht mit vergleichbaren
Sicherheitsfortschritten einher ([Claim](../claims/sicherheit-generierter-code.md)).
Der Befund ist zwar anbieter- und benchmarkgebunden, zeigt aber einen
Mechanismus, der unabhängig davon gilt: Modelle optimieren auf ein plausibles
Ergebnis, nicht auf die Abwesenheit von Angriffspfaden. Sicherheit muss deshalb
Teil des Auftrags, der Architektur und der automatisierten Lieferkette sein.

## So setzt man es um

1. **Sicherheitsanforderungen früh klären:** Datenklassen, Vertrauensgrenzen,
   Authentifizierung, Autorisierung, Umgang mit externer Eingabe und
   Missbrauchsszenarien gehören in Spezifikation und Bedrohungsmodell.
2. **Abhängigkeiten und Geheimnisse kontrollieren:** Lockfiles, freigegebene
   Paketquellen, Herkunfts- und Integritätsprüfung sowie Secret Scanning nutzen.
   Keine echten Zugangsdaten in Prompts, Repository oder Agentenumgebung.
3. **Automatisiert prüfen:** Statische Analyse, Abhängigkeitsprüfung, Secret
   Scanning, IaC- und Containerprüfung in CI; für erreichbare Dienste auch
   dynamische Tests. Prüfungen pipelinetauglich machen und Funde mit Frist versehen.
4. **Menschlich entscheiden:** Änderungen an Authentifizierung, Kryptografie,
   Zahlungsflüssen, Datenbankmigrationen und Rechten brauchen fachkundiges Review.
   Agenten dürfen sichere Fixes vorschlagen, aber nicht ihre eigene Freigabe erteilen.
5. **Begrenzen und beobachten:** Agenten in isolierten Umgebungen mit minimalen
   Rechten arbeiten lassen; Logs, Monitoring und Patchprozess für den Betrieb
   mitdenken. Sicherheit ist eine laufende Eigenschaft, kein einmaliges Gate.

Angriffe über Inhalte, die der Agent selbst liest, behandelt
[20 Prompt Injection](20_prompt-injection.md).

## Wo es endet

Scanner finden nur, was sie erkennen; viele Fehler entstehen aus falscher
Produktlogik oder fehlendem Bedrohungsverständnis. Die 45 Prozent aus Veracodes
Benchmark sind keine Rate für euer Projekt. Der Anbieter verkauft
Sicherheitswerkzeuge, und die vollständige Methodik ist hier nicht auditiert.
Sicherheit lässt sich nicht vollständig automatisieren oder an ein Modell delegieren.

## Belege und Verbindungen

- [Claim: Sicherheit generierten Codes](../claims/sicherheit-generierter-code.md)
- [Quelle: Veracode 2025](../sources/veracode-2025.md) · [Claude Code Best Practices](../sources/claude-code.md) · [DORA AI Capabilities Model](../sources/dora-ai-capabilities.md)
- [09 Deterministische Leitplanken](09_deterministische-leitplanken.md) · [08 Ausführbare Prüfungen](08_ausfuehrbare-pruefungen.md) · [07 Autonomiestufen](07_autonomiestufen.md) · [11 Menschliche Verantwortung](11_menschliche-verantwortung.md)
