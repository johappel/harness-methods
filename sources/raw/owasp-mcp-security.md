# Rohauszug – MCP Security Cheat Sheet

- Original: https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html
- Abgerufen: 2026-12-22
- Art: gekürzter, wörtlicher Auszug; kein vollständiger Seitenspiegel
- Schreibweise: Hervorhebungen und Links entfernt; Wortlaut und Zeichensetzung beibehalten

## untrusted-response

> Treat every tool response as untrusted data, including responses from approved servers.

## pin

> Pin tool definitions with cryptographic hashes and verify before each execution.

## sandbox

> Sandbox local MCP servers in containers or restricted environments.

## approval

> Never auto-approve tool calls, especially in multi-server setups.
