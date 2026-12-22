---
type: pflege-auftrag
id: 2026-12-22-ralph-grenze-mit-pflege-verbinden
titel: "Ralph-Grenze mit Pflege verbinden"
status: eingegangen
erstellt: 2026-12-22
ausloeser: "Lückenschau vom 2026-12-22: Die Ralph-Schleife in 08 nennt die Grenze des Urhebers (bestehender Code), das Pflegekonzept 12 nicht."
betroffen: ["concepts/08_ausfuehrbare-pruefungen.md", "concepts/12_pflege-durch-reparatur.md", "_meta/beziehungen.md"]
---
# Pflegeauftrag: Ralph-Grenze mit Pflege verbinden

## Auslöser und Beobachtung

Die Ralph-Schleife steht in [08 Ausführbare Prüfungen](../../concepts/08_ausfuehrbare-pruefungen.md)
und nennt die [Grenze des Urhebers](../../claims/ralph-grenze-bestandscode.md): nicht für bestehenden Code.
Das Pflegekonzept [12](../../concepts/12_pflege-durch-reparatur.md) behandelt genau diesen Fall, verweist aber nicht auf Ralph.
Im Beziehungsregister fehlt die Spannung zwischen beiden.

## Gewünschte Wirkung

- Die Grenze der Ralph-Schleife bei bestehendem Code ist von 08 aus und von 12 aus auffindbar.
- Die Spannung zwischen Dauerschleife und gezielter Reparatur steht typisiert im Beziehungsregister.
- Ausdrücklich nicht: keine neue Quelle, kein neuer Claim, keine Bewertung von Ralph als Werkzeug, keine Neustrukturierung.

## Bekannte betroffene Dateien

- `concepts/08_ausfuehrbare-pruefungen.md`
- `concepts/12_pflege-durch-reparatur.md`
- `_meta/beziehungen.md`

## Grenzen

- Nur die Belege, die bereits im Bestand liegen (Claims `ralph-mechanik`, `ralph-grenze-bestandscode`).
- Die Analyse ändert nichts am Bestand; Umsetzung erst nach dokumentierter Freigabe.
- Freigabe durch den Menschen (johappel), nicht durch den analysierenden Agenten.
