---
type: concept
id: produktabsicht
titel: "01 Produktabsicht – Nutzen vor Code"
cluster: richtung
reife: bewaehrt
beleglage: mittel
status: aktuell
aktualisiert: 2026-12-22
quellen: [dora-ai-capabilities]
---
# 01 Produktabsicht – Nutzen vor Code

> **Kurz gesagt:** Bevor Code entsteht, muss klar sein, welches Nutzerproblem
> gelöst wird, woran Erfolg erkennbar ist und was bewusst nicht gebaut wird.

## Worum es geht

KI senkt die Kosten für Code, nicht für die falsche Richtung. DORA beschreibt
Nutzerfokus als Faktor, der den Zusammenhang zwischen KI-Adoption und
Teamleistung moderiert: Wer sein Ziel kennt, setzt schnelleres Bauen für den
Nutzer ein; wer es nicht kennt, verstärkt womöglich nur Aktivität
([DORA Capabilities](../sources/dora-ai-capabilities.md#kernaussagen)).
Die Produktabsicht ist deshalb der erste Filter für jede Spezifikation und jeden
Agentenauftrag.

## So setzt man es um

1. **Problem und Person schärfen:** Wer hat welches Problem, wie wird es heute
   umgangen, und welches Verhalten soll sich ändern?
2. **Ergebnis und Signal festlegen:** Eine überprüfbare Nutzer- oder
   Geschäftskennzahl plus ein Frühwarnsignal, das auch eine Verschlechterung zeigt.
3. **Grenzen ziehen:** Nicht-Ziele, Datenschutz- und Sicherheitsrahmen,
   betriebliche Einschränkungen und Abbruchkriterien notieren.
4. **Belege einholen:** Supportfälle, Interviews, Analytics oder ein
   Usability-Test statt interner Vermutungen. Ein Prototyp darf eine Hypothese
   prüfen; seine Ausgabe ist dann Lernmaterial, kein Produktionsversprechen.
5. **Nach jeder Scheibe prüfen:** Hat sich das Signal bewegt? Wenn nein:
   Annahme ändern oder stoppen, nicht einfach mehr Features generieren.

## Wo es endet

Eine Absicht ist kein Lastenheft und kein Ersatz für Nutzerkontakt. Metriken
können unvollständig, verzögert oder manipulierbar sein. In explorativen
Vorhaben bleibt die Richtung zunächst Hypothese; ein leichtes Experiment ist
dann angemessener als ein ausgearbeiteter Business Case. DORA zeigt einen
Zusammenhang, keinen Garantiesatz für jedes Team.

## Belege und Verbindungen

- [Claim: KI als Verstärker](../claims/ki-als-verstaerker.md)
- [Quelle: DORA AI Capabilities Model](../sources/dora-ai-capabilities.md)
- [02 Spec-first](02_spec-first.md) · [13 Wirkung statt Output](13_wirkung-statt-output.md) · [11 Menschliche Verantwortung](11_menschliche-verantwortung.md) · [03 Kontext-Kuratierung](03_kontext-kuratierung.md) · [05 Kleine Batches](05_kleine-batches.md) · [10 Sicherheit als Pflichtprüfung](10_sicherheit-als-pflichtpruefung.md)
