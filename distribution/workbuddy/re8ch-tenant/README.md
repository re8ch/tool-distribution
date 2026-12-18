# Re8ch for WorkBuddy

This connector reuses the production Re8ch tenant MCP and its browser OAuth
flow. It does not introduce a separate administrator connector or tool set.

## Review package

- Endpoint: `https://tools.service.re8ch.com/tenant-native/mcp`
- Transport: `streamableHttp`
- Authorization: WorkBuddy server-side OAuth with MCP dynamic client
  registration (`mcp_oauth`)
- OAuth scopes: `openid profile email offline_access`
- Minimum WorkBuddy version: `4.24.0`

Before resubmitting, Re8ch must allow the official WorkBuddy client names and
callback hosts listed in the WorkBuddy Connector specification. No client
secret belongs in this package.

## Minimum acceptance

1. Connect and complete browser OAuth.
2. Discover organization context, BYOC, Observability, Runtime Registry,
   Agent Directory and dynamic Skill entry points.
3. Switch organization and confirm capabilities and Skills refresh.
4. Read Agent Directory and run one Observability read-only request.
5. Confirm legacy compatibility tools remain discoverable.
