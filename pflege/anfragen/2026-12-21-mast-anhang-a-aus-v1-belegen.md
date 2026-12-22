---
type: pflege-auftrag
id: 2026-12-21-mast-anhang-a-aus-v1-belegen
titel: "MAST Anhang A aus v1 belegen"
status: eingegangen
erstellt: 2026-12-21
ausloeser: "Folgefall zur blockierten Quellenaufnahme 2026-12-21-quellenaufnahme-agenten-teams. Der Claim mast-fehlermodi konnte die Zählungen je Kategorie nicht belegen, weil Anhang A im Prüflauf nicht zeichengenau gelesen wurde. Auf Wunsch von Joachim wird die neue Revision angelegt; ein blockierter Fall nimmt im Werkzeug keine neue Revision an."
betroffen: []
---
# Pflegeauftrag: MAST Anhang A aus v1 belegen

## Auslöser und Beobachtung

Der Fall [Quellenaufnahme Agenten-Teams](../entscheidungen/2026-12-21-quellenaufnahme-agenten-teams.md)
steht auf `blockiert`. Die Abweichung betrifft den Claim `mast-fehlermodi`: Die Zählungen
5/6/3 je Kategorie aus Anhang A fehlen, weil sie im v3-Volltext nicht zeichengenau gelesen
werden konnten. Ein Abruf der Fassung arXiv 2503.13657v1 hat Anhang A lesbar gemacht. Die
drei Zählsätze und die Überschriften A.1 bis A.3 stammen aus v1, nicht aus v3.

## Gewünschte Wirkung

- Ein eigener Rohauszug für Anhang A der Fassung v1, gekennzeichnet als v1.
- Ein neuer Claim, der nur die Zählungen aus v1 behauptet und die Version im Text nennt.
- Der bestehende Claim `mast-fehlermodi` bleibt auf die Aussagen aus v3 beschränkt und
  verweist auf den neuen Claim.

Ausdrücklich nicht: keine Modusnamen, keine Modus-Codes (der Code FM-3.3 steht in v1
zweimal), keine Aussage über die Zählungen in v3, keine Änderung an Konzepten,
Beziehungen oder anderen Quellen.

## Bekannte betroffene Dateien

- `sources/raw/mast-fehlertaxonomie.md`
- `sources/mast-fehlertaxonomie.md`
- `claims/mast-kategorien-v1.md`
- `claims/mast-fehlermodi.md`

## Grenzen

- Nur die Quelle MAST; keine Neustrukturierung der Claims.
- Die drei Zählsätze und die Überschriften müssen vor der Umsetzung gegen den Volltext der
  Fassung v1 geprüft werden, durch einen Menschen oder einen getrennt benannten Prüf-Agenten.
- Die Freigabe liegt bei einem Menschen oder einem getrennt benannten Prüf-Agenten.
