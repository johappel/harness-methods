---
type: concept
id: menschliche-verantwortung
titel: "11 Menschliche Verantwortung – Prüfen, entscheiden, lernen"
cluster: qualitaet
reife: bewaehrt
beleglage: mittel
status: aktuell
aktualisiert: 2026-12-20
quellen: [dora-2025, stackoverflow-2025, claude-code, openai-harness]
---
# 11 Menschliche Verantwortung – Prüfen, entscheiden, lernen

> **Kurz gesagt:** Nicht der Agent trägt die Verantwortung, sondern das Team:
> Es setzt Ziele, prüft Ergebnisse, entscheidet über Risiken und erhält seine
> Fähigkeit, fundiert zu urteilen.

## Worum es geht

KI verschiebt die menschliche Arbeit vom Tippen zum Steuern, Prüfen und
Entscheiden. DORA beschreibt eine „Verification Tax“: Der Zeitgewinn beim
Schreiben wandert häufig zum Reviewer, dessen Aufmerksamkeit stärker belastet
wird ([Claim](../claims/durchsatz-und-instabilitaet.md)). Die
Stack-Overflow-Umfrage zeigt entsprechend mehr Misstrauen als Vertrauen in die
Genauigkeit und die häufige Frustration „fast richtig, aber nicht ganz“
([Claim](../claims/nutzung-und-vertrauen.md)). Gleichzeitig warnt DORA davor,
dass zu viel Delegation das Lernen und die Entwicklung tiefer Expertise
untergraben kann. Verantwortung ist deshalb nicht nur eine Freigabezeile.

## So setzt man es um

1. **Eigentümerschaft benennen:** Jede Änderung hat eine Person, die sie
   fachlich erklärt und für das Ergebnis einsteht. Was niemand erklären kann,
   wird nicht allein wegen grüner Tests gemergt.
2. **Auf Wirkung prüfen:** Review konzentriert sich auf Spezifikationserfüllung,
   Architektur, Datenflüsse, Sicherheit und Testqualität. Mechanische Dinge
   übernehmen Formatierer, Linter und automatisierte Vorprüfungen.
3. **Prüflast begrenzen:** Kleine Batches, klare Definition von „fertig“ und
   Vorprüfung durch den Autor oder einen Prüf-Agenten verhindern, dass der
   menschliche Reviewer zum Flaschenhals und zur Abnickinstanz wird.
4. **Lernen schützen:** Komplexe Architekturentscheidungen gemeinsam
   durchdenken, kritische Komponenten auch einmal ohne Agent bearbeiten,
   Fehlannahmen im Nachgang dokumentieren und Junior/Senior-Paare bilden.
5. **Hochrisiko nicht delegieren:** Bei Sicherheit, Datenschutz, Migrationen
   und öffentlicher Wirkung bleiben menschliche Entscheidung und Freigabe
   ausdrücklich erhalten.

## Wo es endet

Menschen prüfen nicht zuverlässig, nur weil sie im Prozess vorkommen; Zeitdruck,
Unverständnis und lange Diffs führen zu oberflächlichem Review. „Der Mensch
entscheidet“ ist ohne Zeit, Kompetenz und Einsicht in die Änderung eine leere
Formel. Der OpenAI-Bericht zeigt, dass bei starker Automatisierung Reviews
teilweise zwischen Agenten wandern – das setzt ausgefeilte Prüfungen und
Vertrauen in die Umgebung voraus, nicht bloß einen menschlichen Namen im Log.

## Belege und Verbindungen

- [Claim: Durchsatz und Instabilität](../claims/durchsatz-und-instabilitaet.md) · [Claim: Nutzung und Vertrauen](../claims/nutzung-und-vertrauen.md)
- [Quelle: DORA 2025](../sources/dora-2025.md) · [Stack Overflow 2025](../sources/stackoverflow-2025.md) · [Claude Code](../sources/claude-code.md) · [OpenAI Harness Engineering](../sources/openai-harness.md)
- [01 Produktabsicht](01_produktabsicht.md) · [05 Kleine Batches](05_kleine-batches.md) · [07 Autonomiestufen](07_autonomiestufen.md) · [08 Ausführbare Prüfungen](08_ausfuehrbare-pruefungen.md) · [10 Sicherheit als Pflichtprüfung](10_sicherheit-als-pflichtpruefung.md) · [13 Wirkung statt Output](13_wirkung-statt-output.md)
