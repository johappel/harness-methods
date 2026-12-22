---
type: source
key: mcp-authorization
titel: "Authorization – Model Context Protocol, Version 2026-07-28"
urheber: "Model Context Protocol"
datum: 2026-07
quelle: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
quelle_typ: anbieterdokumentation
status: geprueft
abgerufen: 2026-12-22
roh: raw/mcp-authorization.md
---
# Authorization – Model Context Protocol, Version 2026-07-28 – Quellennotiz

## Was die Quelle ist

Protokollspezifikation zur Autorisierung zwischen MCP-Client und MCP-Server. Genutzt wird der [Rohauszug](raw/mcp-authorization.md).

## Kernaussagen

- Der Client fragt Schutzressourcen im Namen eines Ressourceninhabers an.
- Clients sollen nur die nötigen Scopes anfordern (SHOULD).
- Server dürfen keine fremden Tokens annehmen oder weiterreichen (MUST NOT).

## Wo sie endet

Protokollregel, kein Nachweis der Umsetzung. Eine eigene Agenten-Identität ist auf der gelesenen Seite nicht definiert; die Unterseite „Security Considerations“ wurde nicht gelesen. Das Datum ist die Versionskennung.

## Verwandte Konzepte

- [22 Konnektoren und Rechte](../concepts/22_konnektoren-und-rechte.md)
