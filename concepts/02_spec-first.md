---
type: concept
id: spec-first
titel: "02 Spec-first – Absicht prüfbar machen"
cluster: richtung
reife: aufkommend
beleglage: begrenzt
status: aktuell
aktualisiert: 2026-12-20
quellen: [spec-kit, dora-ai-capabilities, claude-code]
---
# 02 Spec-first – Absicht prüfbar machen

> **Kurz gesagt:** Eine kurze, versionierte Spezifikation hält Problem,
> Abnahmekriterien und Grenzen vor der Implementierung fest; sie wird mit dem
> Gelernten gepflegt, nicht als Wasserfall-Dokument eingefroren.

## Worum es geht

Beim Spec-first-Ansatz wird zuerst geklärt, *was* und *warum* etwas gelten soll,
bevor der Agent *wie* implementiert. Spec Kit beschreibt dafür den Ablauf
Specify → Plan → Tasks → Implement → Converge: Jedes Artefakt speist das nächste
und wird am Ende gegen die Spezifikation geprüft
([Spec Kit](../sources/spec-kit.md#kernaussagen)). DORA nennt Spec-Driven
Development ein aufkommendes Muster, um LLMs stärker an Nutzerbedürfnissen
auszurichten. Der Nutzen liegt im Klären und Prüfen der Absicht, nicht im
Erzeugen möglichst vieler Dokumente.

## So setzt man es um

1. **Klären statt annehmen:** Ein Agent oder eine Person interviewt die
   Auftraggeberin zu Ziel, Ausnahmen, Daten, Fehlerfällen und Nicht-Zielen.
   Ergebnis ist eine kurze Spezifikation, die eine neue Person versteht.
2. **Abnahmekriterien operationalisieren:** Beispiele oder Szenarien, die klar
   bestanden oder nicht bestanden werden können; jede Kernanforderung hat einen
   Bezug zu mindestens einem Test.
3. **Menschlich abnehmen:** Der fachlich Verantwortliche prüft die Spezifikation,
   bevor Implementierungsaufwand entsteht. Offene Punkte bleiben sichtbar.
4. **Plan und Aufgaben ableiten:** Der Agent plant die Umsetzung aus der
   Spezifikation und markiert Annahmen, statt sie stillschweigend zu ergänzen.
5. **Konvergieren und nachziehen:** Diff und Testergebnisse mit der Spezifikation
   vergleichen. Ändert sich die Absicht, wird zuerst die Spezifikation
   aktualisiert; ein reiner Bugfix braucht dagegen kein neues Dokument.

## Wo es endet

Spec-first ist kein Garant für bessere Software. Ein allgemeiner Produktivitäts-
oder Qualitätsvorsprung ist mit den hier herangezogenen Quellen nicht belegt
([Claim](../claims/spec-first-reifegrad.md)). Lange Spezifikationen rosten,
erzeugen Pflegeaufwand und können Scheinpräzision vortäuschen. Für kleine,
klar umrissene Änderungen genügen oft Ticket und Akzeptanztest. Die Spezifikation
ersetzt weder Nutzerkontakt noch Sicherheitsanalyse.

## Belege und Verbindungen

- [Claim: Reifegrad von Spec-Driven Development](../claims/spec-first-reifegrad.md)
- [Quelle: GitHub Spec Kit](../sources/spec-kit.md) · [DORA Capabilities Model](../sources/dora-ai-capabilities.md) · [Claude Code Best Practices](../sources/claude-code.md)
- [01 Produktabsicht](01_produktabsicht.md) · [08 Ausführbare Prüfungen](08_ausfuehrbare-pruefungen.md) · [04 Repository als Gedächtnis](04_repo-als-gedaechtnis.md) · [05 Kleine Batches](05_kleine-batches.md)
