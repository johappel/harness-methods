---
type: pflege-ergebnis
id: 2026-12-22-konnektoren-rechte-und-datenklassen
status: umgesetzt
abgeschlossen: 2026-12-22
analyse: "../../01_analyse/output/2026-12-22-konnektoren-rechte-und-datenklassen.md"
geaenderte_dateien: ["CONTEXT.md", "_meta/beziehungen.md", "concepts/04_repo-als-gedaechtnis.md", "concepts/16_interpretable-context-methodology.md", "claims/freigabe-je-aktion.md", "claims/lfdi-grundsaetze-agenten.md", "claims/lfdi-zugriffsrechte.md", "claims/mcp-enge-scopes.md", "concepts/22_konnektoren-und-rechte.md", "concepts/23_datenklassen.md", "sources/anthropic-trustworthy-agents.md", "sources/lfdi-mv-ki-leitfaden.md", "sources/mcp-authorization.md", "sources/raw/anthropic-trustworthy-agents.md", "sources/raw/lfdi-mv-ki-leitfaden.md", "sources/raw/mcp-authorization.md", "log.md"]
---
# Pflegeergebnis: Konnektoren, Rechte und Datenklassen

## Umsetzung

Drei Quellen mit Rohauszügen, vier Claims, Konzepte 22 und 23, Ergänzungen in 04 und 16, Routen und sechs Beziehungen. Wortlaut der Zitate am Original geprüft.

## Ausgeführte Prüfungen

- `links.py` – 0 kaputte Links
- `viz.py`, `index.py` – gebaut
- `check.py` – PASS

## Abweichungen und offene Punkte

Der LfDI-Leitfaden ist als `forschungsbericht` typisiert, weil das Schema keinen passenden Typ für Behördenleitfäden hat. Offen: belegtes Klassenschema, eigene Agenten-Identität.
