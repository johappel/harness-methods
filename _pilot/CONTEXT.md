# Pilot – Eingang, Entscheidung, Abschluss

Kleiner Testbetrieb für wiederkehrende Agentenarbeit nach dem Muster der
Interpretable Context Methodology. Ordner tragen Reihenfolge und Zustand,
Markdown-Dateien sind die Übergaben, ein Mensch entscheidet an den markierten
Stellen. Ein Lauf folgt [AGENTS.md](AGENTS.md).

**Testdaten statt Echtbetrieb.** Dieser Pilot ist Stufe 1: Der Agent arbeitet
unter `_pilot/` und hat keine Werkzeuge für Versand, Upload, Netzwerk oder
Zahlungen. Einzige Ausnahme ist der optionale Übernahmevorschlag: Er legt einen
Pflegefall unter `pflege/anfragen/` und dessen Analyse unter
`pflege/01_analyse/output/` an, verändert aber keine Wissensnotizen, Claims,
Quellen oder Beziehungen. Die Schreibgrenze ist eine Harness-Regel, keine
geprüfte Rechteisolierung. Deshalb zunächst nur erfundene Testfälle einlegen –
keine vertraulichen Ausschreibungen, Preise, Personendaten oder
Rechteunterlagen.

## Landkarte

| Ordner | Rolle | Schreibt |
|---|---|---|
| `Eingang/neu/` | neue Aufträge, Fragen oder Ereignisse; Dateiname = ID | Mensch |
| `Eingang/unklar/` | nicht auswertbare Eingänge | Agent |
| `Eingang/verarbeitet/` | Original nach Anlage des Auftrags | Agent |
| `Auftraege/<id>/` | ein Auftrag, Kopie von `Auftraege/_vorlage/` | Agent |
| `Entscheidungen/offen/` | blockierende Fragen an den Menschen | Agent |
| `Entscheidungen/entschieden/` | beantwortete Entscheidungen | Agent (nach Antwort) |
| `Pruefhinweise/offen/` | nicht blockierende Unsicherheiten | Agent |
| `Pruefhinweise/erledigt/` | erledigte Hinweise | Agent (nach Erledigung) |
| `Abschluesse/` | ein Abschlussbericht je Auftrag | Agent |
| `Laeufe/` | Protokoll eines Laufs | Agent |
| `_shared/` | wiederkehrendes Referenzmaterial | Team |
| `_vorlagen/` | Vorlagen für alle Datensorten | Vorlage |
| `beispiele/` | synthetischer Testeingang, nicht Teil der Warteschlange | Beispiel |
| `UEBERSICHT.md` | generierte Ansicht: Eingang, Aufträge, Offenes | Skript |

Die generierte Ansicht entsteht mit `python -I _pilot/_tools/uebersicht.py` und
wird nicht von Hand bearbeitet. Eine App gibt es in diesem Pilot bewusst nicht;
geführt wird die Übersicht über die Dateien oder auf Nachfrage im Harness.

## Der Kreislauf

1. Einen Eingang nach `Eingang/neu/<id>.md` legen, Vorlage
   `_vorlagen/eingang.md`; die ID ist der Dateiname ohne `.md`
   (z. B. `20261220-pitch-test`).
2. Einen Lauf im Harness auslösen – manuell oder als geplanter Auftrag.
3. Der Agent legt aus der Vorlage einen Auftrag an und arbeitet die Stufen ab.
   Braucht er eine Entscheidung, schreibt er sie nach `Entscheidungen/offen/`
   und wartet.
4. Der Mensch öffnet die Datei, füllt unten die Antwort aus und setzt im
   Frontmatter `status: entschieden`. Der nächste Lauf verschiebt sie nach
   `Entscheidungen/entschieden/` und arbeitet weiter.
5. Prüfhinweise funktionieren genauso: im Dokument unten antworten, oben
   `status: erledigt` setzen. Sie blockieren die Arbeit nicht.
6. Am Ende steht der Abschlussbericht unter `Abschluesse/<id>.md`, und
   `UEBERSICHT.md` zeigt den neuen Stand.
7. Trägt das Ergebnis allgemein in den Wissensbestand, kann der Agent
   „Übernahme vorschlagen“: Er legt nach den Pflege-Regeln einen Pflegefall an
   und schreibt die 01-Analyse samt Entscheidungsblatt, das auf Freigabe wartet.

Alle Rollen- und Zustandsangaben stehen im Frontmatter der jeweiligen Datei.
Ein Fakt hat einen Ort; die Stufe schreibt ihre Ergebnisse in `output/`, der
Abschlussbericht verlinkt sie, statt Inhalte zu kopieren.

## Übernahme in den Wissensbestand

Ein abgeschlossener Auftrag kann einen Übernahmevorschlag auslösen. Der Agent
legt dann nach den [Pflege-Regeln](../pflege/CONTEXT.md) einen Pflegefall an
und führt die [01-Analyse](../pflege/01_analyse/CONTEXT.md) bis zur
Freigabegrenze: `pflege/anfragen/<id>.md`,
`pflege/01_analyse/output/<id>.md` und das Entscheidungsblatt
`pflege/entscheidungen/<id>.md` mit `status: wartet_auf_freigabe`. Der
Vorschlag verlinkt die Pilotbelege, statt sie zu kopieren.

Das ist der einzige Schreibweg aus dem Pilot in den Bestand hinein. Erst ein
Mensch (oder ein getrennt benannter Prüf-Agent) erteilt die Freigabe; ein
separater Lauf setzt ausschließlich das freigegebene Delta um. Der Pilot-Lauf
selbst ändert keine Konzept-, Quellen- oder Claim-Notiz, keine Beziehung und
kein `log.md`.

## Was dieser Pilot nicht kann

- Keine automatische Auslösung: Dafür wird der Harness-Planer oder ein
  manueller Aufruf verwendet. Der Pilot selbst enthält keinen Scheduler.
- Keine harte Rechteprüfung: Agent und Mensch teilen sich das Dateisystem.
  „Entschieden“ ist hier ein Protokoll, keine Sicherheitsgrenze.
- Keine Zielsystem-Anbindung: Ergebnisse sind Markdown-Dateien; E-Mail,
  Redaktionssysteme oder Uploads bleiben außen vor.
- Keine Garantie für inhaltliche Qualität: Prüfungen sind Modellprüfungen nach
  Vertrag. Recht, Budget und kreative Auswahl prüft und verantwortet ein Mensch.
- Keine automatische Wissensübernahme: Ein Übernahmevorschlag wartet auf
  Freigabe und wird erst in einem getrennten Pflege-Lauf angewendet.

Zum Ausprobieren: [synthetischer Pitch-Testfall](beispiele/pitch-test.md) nach
`Eingang/neu/` kopieren und einen Lauf auslösen.
