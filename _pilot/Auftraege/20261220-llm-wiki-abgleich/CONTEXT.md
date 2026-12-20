# Auftrag – Landkarte und Stufen

Jeder Auftrag ist eine Kopie dieser Vorlage. Der Einstieg ist
[auftrag.md](auftrag.md). Platzhalter in spitzen Klammern beim Anlegen
ersetzen; Status und Fortschritt pflegt der Agent.

| Stufe | Job | Vertrag | Ergebnis |
|---|---|---|---|
| 01 | Eingang verstehen und klären | [01_verstehen/CONTEXT.md](01_verstehen/CONTEXT.md) | `01_verstehen/output/verstaendnis.md` |
| 02 | Gewünschtes Artefakt erarbeiten | [02_bearbeiten/CONTEXT.md](02_bearbeiten/CONTEXT.md) | `02_bearbeiten/output/…` |
| 03 | Prüfen und abschließen | [03_abschluss/CONTEXT.md](03_abschluss/CONTEXT.md) | `Abschluesse/<id>.md` |

Regeln für jede Stufe:

- Nur die im Stufenvertrag genannten Inputs lesen, nicht den ganzen Workspace.
- Die Stufe endet mit `check.md` im Stufenordner. Erste Zeile: `pass` oder
  `fail: <Grund>`. Ein `fail` stoppt den Auftrag.
- Ein blockierender Entscheidungsbedarf führt zu einer Datei unter
  `Entscheidungen/offen/` und `status: wartet_auf_entscheidung` in
  `auftrag.md`; danach stoppt dieser Auftrag für den Lauf.
- Unsicherheiten, die dennoch weitergearbeitet werden können, werden ein
  Prüfhinweis unter `Pruefhinweise/offen/`.
- Geschrieben wird nur unter `_pilot/`; nichts wird versandt oder hochgeladen.
