# Rohauszug – AI Agent Security Cheat Sheet

- Original: https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html
- Abgerufen: 2026-12-22
- Art: gekürzter, wörtlicher Auszug; kein vollständiger Seitenspiegel
- Schreibweise: Hervorhebungen und Links entfernt; Wortlaut und Zeichensetzung beibehalten

## least-privilege

> Grant agents the minimum tools required for their specific task.

## fail-closed

> Fail closed. Some hook implementations let the action proceed when the hook crashes or times out, so configure the hook to block on failure where the platform supports it (for example, Claude Code's onFailure setting) and test it.

## hook-limits

> Limits: a hook only sees what the agent sends through it. It does not replace least privilege, short-lived credentials, egress policy or sandboxing, and exfiltration split across several separate calls is hard to catch at a single action.
