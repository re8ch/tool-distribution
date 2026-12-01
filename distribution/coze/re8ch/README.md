# Re8ch for Coze and existing Doubao publications

Use `plugin-metadata.json` to create or update the MCP plugin in Coze. Coze
creates MCP plugins through its web form rather than by importing a portable
plugin archive, so the OAuth client identifier and secret must be registered
and stored in Coze's approved credential fields; never commit them here.

## Required configuration

- Name: `Re8ch`
- Type: `MCP`
- URL: `https://tools.service.re8ch.com/tenant-native/mcp`
- Authorization: `OAuth > standard`
- Scopes: `openid profile email offline_access`
- Icon: `plugins/re8ch-tenant/.claude-plugin/icon.png`

After Coze synchronizes the tools, verify organization context, capabilities,
BYOC, Monitoring, Runtime Registry, Agent Directory, and dynamic Skill tools.
Switch to another authorized organization, repeat those reads, then restore the
original organization before publishing.

Coze removed the new-publication path to Doubao on 2026-07-01. Existing Doubao
publications are unaffected and may be updated from their existing publication
record, but a new Doubao listing cannot currently be created. Do not represent
a Coze store publication as a Doubao listing.
