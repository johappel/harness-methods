---
type: concept
id: ausfuehrbare-pruefungen
titel: "08 Ausführbare Prüfungen – Fertig heißt bestanden"
cluster: qualitaet
reife: bewaehrt
beleglage: mittel
status: aktuell
aktualisiert: 2026-12-22
quellen: [claude-code, openai-harness, dora-2025, huntley-ralph, thoughtworks-ralph]
---
# 08 Ausführbare Prüfungen – Fertig heißt bestanden

> **Kurz gesagt:** Ein Agent ist erst fertig, wenn ein unabhängiges Signal –
> Test, Build, Linter oder Laufzeitprüfung – den Zielzustand bestätigt, nicht
> wenn seine Antwort überzeugend klingt.

## Worum es geht

Claude Code hält an, sobald die Arbeit „fertig aussieht“. Gibt man ihm dagegen
eine Prüfung mit Bestehen/Fehlschlagen, kann es die Schleife aus Ändern, Prüfen,
Lesen und Nachbessern selbst schließen
([Quelle](../sources/claude-code.md#kernaussagen)). Im OpenAI-Bericht nutzen
Agenten Tests, Linter, CI, Browsersteuerung sowie Logs und Metriken, um Bugs zu
reproduzieren und Fixes zu belegen. Ausführbare Prüfungen verwandeln
Absichtserklärungen in überprüfbare Fakten und entlasten menschliche Reviews
von mechanischer Fehlersuche.

## So setzt man es um

1. **„Fertig“ definieren:** Welche genauen Befehle müssen grün sein? Welche
   Abnahmekriterien aus der Spezifikation werden wodurch geprüft?
2. **Reproduzieren vor reparieren:** Bei einem Fehler zuerst einen
   fehlschlagenden Test oder eine reproduzierbare Prüfung schreiben, dann die
   kleinste Änderung machen und den Test grün laufen lassen.
3. **Prüfpyramide nutzen:** Schnelle Format-, Typ- und Unit-Prüfungen zuerst,
   danach Integration, End-to-End-Verhalten und bei Bedarf Laufzeit- oder
   Lastgrenzen. Kritische Nutzerpfade auch wirklich in der laufenden Anwendung prüfen.
4. **Prüfungen nicht weichspülen:** Tests nicht löschen, überspringen oder
   Erwartungen anpassen, nur damit der Agent fertig wird. Änderungen an Tests
   sind Teil des Reviews.
5. **Flakiness und Lücken sichtbar halten:** Wiederholte Fehlschläge,
   ungetestete Annahmen und nicht abgedeckte Spezifikationspunkte dokumentieren.

**Ralph-Schleife:** Ein Agent läuft mit festem Auftrag immer wieder mit frischem
Kontext ([Claim](../claims/ralph-mechanik.md)). Guards dafür: Tests und statische
Analyse als Gegendruck, eine Aufgabe je Durchlauf, Commit nur bei Grün, dazu
Sandbox und ein Limit für Durchläufe und Kosten (die letzten beiden sind eigene
Vorschläge). Nicht für bestehenden Code übernehmen, ohne die
[Grenze des Urhebers](../claims/ralph-grenze-bestandscode.md) zu kennen. Für Pflege an bestehendem Code gilt diese Grenze ausdrücklich; siehe [12 Pflege als Reparatur](12_pflege-durch-reparatur.md).

## Wo es endet

Tests können falsch, unvollständig oder selbst KI-generiert sein. Ein Agent kann
auf einen Test hin optimieren, ohne die Absicht zu erfüllen. Grüne Tests
beweisen weder Sicherheit noch Nutzerwert noch Wartbarkeit. Mehr Prüfungen
kosten Zeit und Rechenleistung. Claude- und OpenAI-Dokumente sind
Praxiserfahrungen, kein Nachweis, dass Tests allein ausreichen.

Eine Messwert-Schleife wie in `karpathy/autoresearch` braucht einen festen
Maßstab, den der Agent nicht ändern kann
([Claim: Messwert-Schleife](../claims/autoresearch-mechanik.md)). Ein
Wissensbestand hat meist keinen Messwert dieser Art; dort bleibt die Prüfung eine
Rückfrage an Menschen oder an eine externe Quelle. Das Repository verbindet sich
im Textbefund nicht mit LLM-Wiki
([Claim: kein Bezug](../claims/autoresearch-kein-llm-wiki-bezug.md)); das ist keine
Aussage über die Absicht des Autors.

## Belege und Verbindungen

- [Claim: Durchsatz und Instabilität](../claims/durchsatz-und-instabilitaet.md)
- [Claim: Messwert-Schleife](../claims/autoresearch-mechanik.md) · [Claim: kein Bezug zum LLM-Wiki](../claims/autoresearch-kein-llm-wiki-bezug.md) · [Quelle: autoresearch](../sources/autoresearch.md)
- [Quelle: Claude Code Best Practices](../sources/claude-code.md) · [OpenAI Harness Engineering](../sources/openai-harness.md) · [DORA 2025](../sources/dora-2025.md)
- [02 Spec-first](02_spec-first.md) · [06 Architektur-Invarianten](06_architektur-invarianten.md) · [09 Deterministische Leitplanken](09_deterministische-leitplanken.md) · [10 Sicherheit als Pflichtprüfung](10_sicherheit-als-pflichtpruefung.md) · [11 Menschliche Verantwortung](11_menschliche-verantwortung.md) · [12 Pflege als Reparatur](12_pflege-durch-reparatur.md)
