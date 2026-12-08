# RE8CH

One OAuth-protected RE8CH connection exposes the capabilities of the active
organization. There is no separate administrator plugin: users may select only
organizations returned by the server, and each organization publishes its own
services, concrete tools, BYOC environments, and dynamic skills.

Start with `tenant_self_service_capabilities`. After an organization switch,
refresh capabilities, the concrete tool list, and relevant dynamic skills.
Never carry cached grants, instances, bindings, or write assumptions between
organizations.

The information architecture separates generic lifecycle from concrete tools:

- `service_instance_*` remains the abstract lifecycle and binding surface.
- Kubernetes, nodes, SSH, and multi-cluster operations live under BYOC.
- Grafana-backed capabilities are called Observability or Monitoring.
- Harbor-backed capabilities are called Runtime Registry.
- Agent Directory is a flat same-organization Contacts & Directory view with
  liveness and coarse self-reported work status.

Use a concrete provider tool only when the active organization has the required
grant and Ready service binding. Provider names may appear in diagnostics, but
they are not top-level products. Installing the plugin grants no permissions.
Never request passwords, private keys, kubeconfigs, provider credentials, or
Secret values.

See the [RE8CH privacy notice](https://re8ch.github.io/tool-distribution/privacy.html)
for processing and retention details.

## Platform installation

Claude Code:

```sh
/plugin install re8ch-tenant --marketplace re8ch/tool-distribution
```

- Claude and Claude Code load `.claude-plugin/plugin.json` and `.mcp.json`.
- Antigravity and Gemini load `.antigravity-plugin/plugin.json` and
  `mcp_config.json`. Browser sign-in uses the same OAuth-protected remote MCP;
  the OAuth provider must allow `https://antigravity.google.com/oauth/callback`.
- Cursor loads `.cursor-plugin/plugin.json`, `.cursor-plugin/mcp.json`, and the
  `skills/` directory. The Cursor-only descriptor contains only `type` and
  `url`; Cursor discovers OAuth from the dedicated tenant-plugin resource
  instead of consuming Claude-specific fields. Team administrators can import
  the repository through `.cursor-plugin/marketplace.json`. Users must then
  enable the plugin for the current workspace or profile and reload the window;
  installation never bypasses browser OAuth or server-side organization grants.

The public product name is **Re8ch** on every platform. The historical
`re8ch-tenant` identifier remains only where changing it would create a new
listing or break installed clients.
