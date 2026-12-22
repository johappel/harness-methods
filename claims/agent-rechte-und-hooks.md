---
type: claim
id: agent-rechte-und-hooks
titel: "OWASP empfiehlt minimale Werkzeuge und sperrende Hooks, die die Sandbox nicht ersetzen"
status: geprueft
geprueft: 2026-12-22
beleglage: begrenzt
quellen: [owasp-agent-security]
---
# OWASP empfiehlt minimale Werkzeuge und sperrende Hooks, die die Sandbox nicht ersetzen

## Behauptung

Agenten erhalten nur nötige Werkzeuge; Hooks sperren bei Fehlern und haben Grenzen.

## Beleg

> Grant agents the minimum tools required for their specific task.

— [Rohauszug owasp-agent-security](../sources/raw/owasp-agent-security.md#least-privilege)

> Fail closed. Some hook implementations let the action proceed when the hook crashes or times out, so configure the hook to block on failure where the platform supports it (for example, Claude Code's onFailure setting) and test it.

— [Rohauszug owasp-agent-security](../sources/raw/owasp-agent-security.md#fail-closed)

> Limits: a hook only sees what the agent sends through it. It does not replace least privilege, short-lived credentials, egress policy or sandboxing, and exfiltration split across several separate calls is hard to catch at a single action.

— [Rohauszug owasp-agent-security](../sources/raw/owasp-agent-security.md#hook-limits)

## Prüfung

Am 2026-12-22 gegen den Rohauszug geprüft. Die Zitate belegen die Aussage als Position der Quelle, nicht ihre Wirksamkeit.

## Sichere Formulierung

OWASP empfiehlt minimale Werkzeuge und bei Fehlern sperrende Hooks; diese ersetzen weder Rechtebegrenzung noch Egress-Regeln oder Sandbox.

## Grenzen

Empfehlung ohne Wirksamkeitsmessung.
