---
type: concept
id: wirkung-statt-output
titel: "13 Wirkung statt Output – Das Gesamtsystem messen"
cluster: pflege
reife: bewaehrt
beleglage: mittel
status: aktuell
aktualisiert: 2026-12-22
quellen: [dora-2025, dora-ai-capabilities, stackoverflow-2025, openai-harness, dora-roi-2026]
---
# 13 Wirkung statt Output – Das Gesamtsystem messen

> **Kurz gesagt:** Nicht Zeilen, Prompts oder PR-Zahl messen, sondern ob Teams
> schneller und stabiler Nutzen liefern – einschließlich Prüfaufwand, Rework,
> Qualität und Erhalt der Lernfähigkeit.

## Worum es geht

KI ist laut DORA ein Verstärker des bestehenden Systems; höhere Adoption kann
mit mehr Durchsatz **und** mehr Instabilität einhergehen
([Claim: Verstärker](../claims/ki-als-verstaerker.md),
[Claim: Durchsatz und Instabilität](../claims/durchsatz-und-instabilitaet.md)).
Zeilen oder Akzeptanzraten sind deshalb unzureichende Erfolgsmaße. Ein weiteres
Beispiel: Die Stack-Overflow-Umfrage zeigt hohe Nutzung bei verhaltenem
Vertrauen ([Claim](../claims/nutzung-und-vertrauen.md)); das ist ein Signal für
Prüf- und Supportbedarf, nicht für Produktivität. Ein nützliches Wirkungsbild
verbindet Liefergeschwindigkeit, Stabilität, Prüfaufwand, Qualität und
Nutzersignal.

## So setzt man es um

1. **Baseline erheben:** Vor einem Pilotvorhaben die heutigen Werte für
   Durchlaufzeit, Deployment-Frequenz, Change Failure Rate, Wiederherstellungszeit,
   Review-Dauer und Rework festhalten – mit klaren Definitionen und ohne
   Leistungsdruck auf einzelne Personen.
2. **Wenige, ausgewogene Indikatoren wählen:** Dazu gehören Nutzer- oder
   Produktsignale, Testqualität, Sicherheitsfunde, Entwicklererfahrung und
   Erhalt der Lernfähigkeit. Daten nur erheben, wenn jemand mit ihnen eine
   Entscheidung treffen wird.
3. **Versteckte Kosten sichtbar machen:** Zeit für Prüfung, Nachbesserung,
   Flaky Tests, Erklärungen und Review-Warteschlangen erfassen. Fragen: Wohin
   wandert die Zeit, die beim Schreiben gespart wurde – und wer trägt die Last?
4. **Pilot begrenzen und entscheiden:** Eine Route, ein Team, ein Zeitraum,
   vorher festgelegte Abbruch- und Ausweitkriterien. Änderungen an mehreren
   Stellschrauben gleichzeitig erschweren die Zuordnung. Nach dem Pilot:
   ausweiten, anpassen oder stoppen und das Gelernte dokumentieren.

## Wenn nach dem ROI gefragt wird

DORA rechnet damit, dass die Einführung zunächst Produktivität und Stabilität
kostet ([Claim: J-Kurve](../claims/dora-roi-j-kurve.md)). Die oft zitierten 39 %
ROI aus demselben Bericht sind ein Rechenbeispiel, keine Messung
([Claim: Beispielrechnung](../claims/dora-roi-beispielrechnung.md)).

Praxisvorschlag für eine eigene Rechnung:

- Die Lernphase als Kosten einplanen, bevor das Vorhaben beginnt.
- Jede Annahme mit Herkunft offenlegen und durch eigene Baseline-Werte ersetzen.
- Mit und ohne den Posten „gesparte Zeit“ rechnen. Als Geld zählt er nur, wenn
  dadurch eine sonst nötige Ausgabe entfällt.
- Mehrere Szenarien zeigen statt einer Zahl.

## Wo es endet

Metriken sind manipulierbar und verschieben bei falschem Anreiz das Verhalten.
DORA-Beobachtungen sind Zusammenhänge, keine Kausalnachweise; kleine Vorher-
Nachher-Vergleiche bleiben anfällig für andere Einflüsse. Vendor-Benchmarks
und Selbsteinschätzungen sind keine Wirkungsmessung. Kennzahlen ersetzen kein
Gespräch über Arbeitsqualität, Risiko und Lernen.

## Belege und Verbindungen

- [Claim: KI als Verstärker](../claims/ki-als-verstaerker.md) · [Claim: Durchsatz und Instabilität](../claims/durchsatz-und-instabilitaet.md) · [Claim: Nutzung und Vertrauen](../claims/nutzung-und-vertrauen.md) · [Claim: OpenAI-Harness-Bericht als Einzelfall](../claims/harness-einzelfall.md) · [Claim: J-Kurve](../claims/dora-roi-j-kurve.md) · [Claim: ROI-Beispielrechnung](../claims/dora-roi-beispielrechnung.md)
- [Quelle: DORA 2025](../sources/dora-2025.md) · [DORA AI Capabilities Model](../sources/dora-ai-capabilities.md) · [Stack Overflow 2025](../sources/stackoverflow-2025.md) · [OpenAI Harness Engineering](../sources/openai-harness.md) · [DORA ROI 2026](../sources/dora-roi-2026.md)
- [01 Produktabsicht](01_produktabsicht.md) · [05 Kleine Batches](05_kleine-batches.md) · [11 Menschliche Verantwortung](11_menschliche-verantwortung.md) · [12 Pflege durch Reparatur](12_pflege-durch-reparatur.md)
