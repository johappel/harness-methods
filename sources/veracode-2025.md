---
type: source
key: veracode-2025
titel: "2025 GenAI Code Security Report (Pressemitteilung)"
urheber: "Veracode"
datum: 2025-07-30
quelle: https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals
quelle_typ: studie
status: geprueft
abgerufen: 2026-12-20
roh: raw/veracode-2025.md
---
# Veracode – Sicherheitslücken in KI-generiertem Code

## Was die Quelle ist

Pressemitteilung zu Veracodes „2025 GenAI Code Security Report“. Das Unternehmen
verkauft Sicherheitsprüfungen. Die Studie ließ über 100 Sprachmodelle 80 kuratierte
Coding-Aufgaben bearbeiten und analysierte die Ergebnisse mit statischer Analyse.
Genutzt wird der [Rohauszug](raw/veracode-2025.md).

## Kernaussagen

- In 45 Prozent der Testfälle führten die Modelle Sicherheitslücken ein, die
  Veracode der OWASP Top 10 zuordnet
  ([study](raw/veracode-2025.md#study), [owasp](raw/veracode-2025.md#owasp)).
- Bei der Wahl zwischen sicherer und unsicherer Implementierung entschieden sich
  die Modelle in 45 Prozent der Fälle für die unsichere Variante
  ([insecure-choice](raw/veracode-2025.md#insecure-choice)).
- Syntaktische Korrektheit und Sicherheit entwickeln sich laut Veracode nicht
  gleich: Die Sicherheitsleistung sei über die Zeit unverändert geblieben
  ([syntax-vs-security](raw/veracode-2025.md#syntax-vs-security)).

## Wo sie endet

Die Aufnahme stammt vom Anbieter von Sicherheitswerkzeugen und ist keine
unabhängige Begutachtung. Das Design ist ein Benchmark aus 80 kuratierten
Aufgaben, nicht eine Zufallsstichprobe realer Projekte; Codevervollständigung
entspricht nicht dem gesamten Agenten-Workflow. Die 45 Prozent sind daher keine
allgemeine Fehlerrate für euren Code. Unklar bleiben Auswahlkriterien,
Schweregrade und die konkrete statische Analyse; die vollständige Studie wurde
hier nicht ausgewertet.

## Verwandte Konzepte

- [08 Ausführbare Prüfungen](../concepts/08_ausfuehrbare-pruefungen.md)
- [09 Deterministische Leitplanken](../concepts/09_deterministische-leitplanken.md)
- [10 Sicherheit als Pflichtprüfung](../concepts/10_sicherheit-als-pflichtpruefung.md)
