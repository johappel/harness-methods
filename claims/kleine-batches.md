---
type: claim
id: kleine-batches
titel: "Kleine Arbeitspakete verbessern laut DORA die Produktwirkung, kosten aber etwas individuelles Tempo"
status: geprueft
geprueft: 2026-12-20
beleglage: mittel
quellen: [dora-ai-capabilities]
---
# Kleine Batches: gut fürs Produkt, nicht immer für das Tempogefühl

## Behauptung

Das DORA AI Capabilities Model verbindet kleine Arbeitspakete mit besserer
Produktleistung und weniger Reibung im KI-unterstützten Entwicklungsprozess.
Gleichzeitig kann die wahrgenommene individuelle Effektivität leicht abnehmen.

## Beleg

> This discipline counteracts the risk of AI generating large, unstable changes, ensuring that speed translates to better product performance.

— [Rohauszug DORA AI Capabilities Model](../sources/raw/dora-ai-capabilities.md#small-batches)

> While AI can generate large amounts of code quickly, large changes are difficult to review, test, and integrate safely.

— [Rohauszug DORA AI Capabilities Model](../sources/raw/dora-ai-capabilities.md#small-batches)

> AI tools excel at helping developers generate a lot of code quickly. The discipline of small batches puts a natural limit on this, which slightly reduces the perceived individual effectiveness gains from AI, but channels that productivity toward a more stable and sustainable delivery process.

— [Rohauszug DORA AI Capabilities Model](../sources/raw/dora-ai-capabilities.md#small-batches)

> The goal is for work units to be completed in a shorter timeframe, ideally lasting only hours to a couple of days. Any batch of code that takes longer than a week to complete is too big.

— [Rohauszug DORA AI Capabilities Model](../sources/raw/dora-ai-capabilities.md#small-batches)

## Prüfung

Am 2026-12-20 gegen den Rohauszug aus Version 2025.1 geprüft. Die ersten beiden
Zitate stützen den Produktnutzen, das dritte die Abwägung beim individuellen
Effektivitätsgefühl, das vierte die praktische Größenheuristik.

## Sichere Formulierung

„DORA findet Anhaltspunkte, dass kleine Arbeitspakete die Produktwirkung von KI
verbessern und Reibung verringern können. Der gefühlte persönliche Tempogewinn
kann dabei etwas kleiner ausfallen. Als Orientierung nennt der Bericht Stunden
bis wenige Tage; mehr als eine Woche gilt dort als zu groß.“

## Grenzen

Beobachtungsdaten und ein normativer Richtwert, kein Naturgesetz. Die
„Ein-Wochen“-Grenze ist eine Empfehlung des Berichts. Kleine Batches ersetzen
weder Tests noch gute Architektur und erzeugen selbst Zerlegungsaufwand.
