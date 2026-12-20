---
type: concept
id: kleine-batches
titel: "05 Kleine Batches – Geschwindigkeit reviewbar halten"
cluster: arbeitsweise
reife: bewaehrt
beleglage: mittel
status: aktuell
aktualisiert: 2026-12-20
quellen: [dora-ai-capabilities, dora-2025, claude-code]
---
# 05 Kleine Batches – Geschwindigkeit reviewbar halten

> **Kurz gesagt:** KI kann große Änderungen in Minuten erzeugen. Reviewbar,
> testbar und sicher integrierbar bleiben sie nur in kleinen, vertikalen Scheiben.

## Worum es geht

Wenn die Codeerzeugung schneller wird, wandert der Engpass zum Prüfen,
Integrieren und Ausliefern. DORA beschreibt kleine Arbeitspakete als Gegenmittel
gegen große, instabile KI-Änderungen: Sie sollen Produktleistung verbessern und
Reibung senken, auch wenn der gefühlte persönliche Tempogewinn dadurch leicht
sinkt ([Claim](../claims/kleine-batches.md)). Dieselbe Studie findet, dass
Zeitgewinne häufig in Prüfung und Kontrolle umverteilt werden
([Claim](../claims/durchsatz-und-instabilitaet.md)). Kleine Batches begrenzen
genau diese Prüflast pro Änderung.

## So setzt man es um

1. **Vertikal schneiden:** Jede Scheibe liefert ein kleines, prüfbares Stück
   Nutzerwert – mit Tests und Akzeptanzkriterien. Nicht erst die ganze
   Oberfläche, dann die ganze Datenbank bauen.
2. **Größe begrenzen:** Eine Änderung, eine Absicht. DORA nennt Stunden bis
   wenige Tage als Orientierung; ein Paket, das länger als eine Woche braucht,
   gilt dort als zu groß. Vor der Generierung zerlegen, nicht danach notdürftig.
3. **Unfertiges ausliefern dürfen:** Feature Flags entkoppeln Deployment von
   Veröffentlichung; trunk-basiertes Arbeiten und WIP-Grenzen verhindern
   parallel auflaufende Großänderungen.
4. **Engpass messen:** Review-Durchlaufzeit, Änderungsgröße, Rework und
   Deployment-Frequenz beobachten. Wird der Review-Stau größer, ist das ein
   Stoppsignal für mehr Generierung.

## Wo es endet

Kleine Scheiben erzeugen Zerlegungs- und Koordinationsaufwand und sind kein
Ersatz für Tests, Architektur oder Rückrollbarkeit. Große Umstrukturierungen
lassen sich nicht immer sofort in kleine Nutzerwert-Scheiben teilen; Techniken
wie Branch by Abstraction oder hinter Flags versteckte Zwischenschritte helfen.
Die „Ein-Woche“-Grenze ist eine Empfehlung, kein Messgesetz.

## Belege und Verbindungen

- [Claim: Kleine Batches](../claims/kleine-batches.md) · [Claim: Durchsatz und Instabilität](../claims/durchsatz-und-instabilitaet.md)
- [Quelle: DORA AI Capabilities Model](../sources/dora-ai-capabilities.md) · [DORA 2025](../sources/dora-2025.md) · [Claude Code](../sources/claude-code.md)
- [06 Architektur-Invarianten](06_architektur-invarianten.md) · [08 Ausführbare Prüfungen](08_ausfuehrbare-pruefungen.md) · [12 Pflege durch Reparatur](12_pflege-durch-reparatur.md) · [13 Wirkung statt Output](13_wirkung-statt-output.md)
