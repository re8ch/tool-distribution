---
name: pg-admin
description: Administer the adopted RE8CH PostgreSQL authority through the protected PG MCP resource.
---

# RE8CH PG Admin

Use only the `re8ch-pg-admin` MCP server. Its RFC 9728 protected-resource
metadata selects PG Identity OpenOAuth; let the client perform dynamic client
registration and authorization code with PKCE S256. Never request or embed a
token, client secret, database password or connection string.

Confirm the authenticated identity resolves to the `admin` Meta tenant and has
platform-admin authorization. Read current state before mutations. For a
migration, call the preview operation with the exact reviewed SQL, then pass
the returned plan hash unchanged to apply together with the approving Issue or
change reference and a stable idempotency key. Do not substitute raw `psql`,
SSH, an internal Service URL or the consumer Re8ch MCP resource.

Installation proves only that the client package is available. ToolHive
instance visibility and runtime readiness require a separately reconciled
Catalog/ToolHive service instance plus a real authenticated consumer probe.
