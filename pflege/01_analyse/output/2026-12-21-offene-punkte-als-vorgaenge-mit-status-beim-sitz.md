---
type: pflege-analyse
id: 2026-12-21-offene-punkte-als-vorgaenge-mit-status-beim-sitz
status: vorschlag
analysiert: 2026-12-21
auftrag: "../../anfragen/2026-12-21-offene-punkte-als-vorgaenge-mit-status-beim-sitz.md"
---
# Pflegeanalyse: Offene Punkte als Vorgänge mit Status beim Sitzungsstart

## 1. Einordnung

Änderung der Ansicht und der Zustände, keine Wissensänderung. Der Einstieg „Menschliche
Gates aktiv vorlegen“ in [AGENTS.md](../../../AGENTS.md) ist bereits vorhanden und verweist
auf [_meta/entscheidungen.md](../../../_meta/entscheidungen.md). Lücke: Die Ansicht listet
nur Entscheidungsblätter mit `wartet_auf_freigabe`. Laufende, blockierte, rückfragende und
noch nicht begonnene Vorgänge sowie Anfragen ohne Analyse erscheinen nicht. Offene Punkte
ohne Entscheidung haben heute keinen Platz.

## 2. Strukturelle Nachbarschaft (ICM-Linkgraph)

Betroffen sind `_tools/entscheidungen.py` (Funktion `render_overview`), die erzeugte Datei
`_meta/entscheidungen.md`, `pflege/CONTEXT.md` (Entscheidungsdialog, Liste der Zustände)
und `AGENTS.md` (nur Formulierung des Einstiegs, falls nötig). Keine Konzepte betroffen.

## 3. Inhaltliche Nachbarschaft (kuratierte Sinnebene)

Keine Zeile im Register betrifft die Ansicht. Zusammenhang: `menschliche-verantwortung`
(bedacht_in `autonomiestufen`): Offene Eigentümerschaft muss sichtbar sein, sonst bleibt
eine Entscheidung unbemerkt. Das stützt die Ansicht, ändert aber kein Register.

## 4. Vorgeschlagenes Delta

| Datei | Aktion | Inhalt / Bezug |
|---|---|---|
| `_tools/entscheidungen.py` | ändern | `render_overview` listet alle Vorgänge, die nicht `umgesetzt` oder `abgelehnt` sind, gruppiert nach Zustand: `eingegangen` (Analyse ausstehend), `vorschlag` / `wartet_auf_freigabe` (Entscheidung ausstehend), `rueckfrage_offen`, `freigegeben`, `in_anwendung`, `blockiert`. |
| `_meta/entscheidungen.md` | neu erzeugt | Über `liste`. |
| `pflege/CONTEXT.md` | ändern | Eine Regel: Jeder offene Befund, jede Lücke und jedes Architektur- oder Prüfproblem wird als Pflegefall angelegt, nicht nur im Chat genannt. Die Liste der Zustände wird um die fehlenden Einträge ergänzt. |
| `AGENTS.md` | optional | Nur wenn der Einstiegstext die neue Gruppierung benennen soll. Standardvorschlag: nicht ändern; der Verweis bleibt gültig. |
| `_meta/schema.md` | nicht ändern | Kein neuer Statuswert nötig: `eingegangen`, `vorschlag`, `wartet_auf_freigabe`, `rueckfrage_offen`, `freigegeben`, `in_anwendung`, `umgesetzt`, `blockiert`, `abgelehnt` decken alle Fälle. |

## 5. Beziehungsdelta

Keine Zeile im Register.

## 6. Nicht ändern / offen

- **Nicht ändern:** Die Zustände selbst und die Freigabe-Regeln.
- **Offen, Entscheidung nötig:** Sollen rein informatorische Befunde, die keine Entscheidung
  brauchen, als eigener Zustand `offen` gelten? Empfehlung: nein. Jeder Befund wird analysiert
  und entschieden, auch wenn das Ergebnis „keine Änderung“ ist. Das hält die Zahl der Zustände
  klein.
- **Offen:** Ob die Ansicht bei sehr vielen abgeschlossenen Fällen beschnitten werden soll.
  Vorschlag: nur nicht abgeschlossene Vorgänge zeigen; abgeschlossene bleiben über
  `pflege/` erreichbar.

## 7. Aufwand und Risiko

Ein überschaubarer Eingriff in `render_overview`, ein Absatz im Pflegevertrag. Risiko: Die
Ansicht wird lang, wenn Vorgänge nicht abgeschlossen werden. Gegenmaßnahme: Abschluss ist
Teil jedes Vorgangs (`abschluss` oder `ablehnen`).

## Übergabe

Der aktuelle Entscheidungsstand steht im
[Entscheidungsblatt](../../entscheidungen/2026-12-21-offene-punkte-als-vorgaenge-mit-status-beim-sitz.md).
Die Analyse ist die angebotene Fassung; ihre Freigabe wird nicht in diesem Dokument eingetragen.
