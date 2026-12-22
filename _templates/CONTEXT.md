# _templates – Vorlagen des Bundles

Ein Job: Jede neue Einheit beginnt als Kopie. Vorlagen werden nicht ausgefüllt
abgelegt. Die Vorlagen des Pilots liegen getrennt unter `_pilot/`.

| Vorlage | Kopie liegt in |
|---|---|
| `concept.md` | `concepts/NN_slug.md` |
| `claim.md` | `claims/<id>.md` |
| `source.md` | `sources/<key>.md` |
| `quelle-raw.md` | `sources/raw/<key>.md` |
| `pflege-auftrag.md` | `pflege/anfragen/<id>.md` |
| `pflege-analyse.md` | `pflege/01_analyse/output/<id>.md` |
| `pflege-entscheidung.md` | `pflege/entscheidungen/<id>.md` |
| `pflege-ergebnis.md` | `pflege/02_anwenden/output/<id>.md` |
