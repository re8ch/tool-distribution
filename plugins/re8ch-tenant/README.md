# Re8ch Tenant

Connect Claude to the RE8CH cloud capabilities available to your organization.
The plugin uses the RE8CH OAuth sign-in flow and one remote MCP endpoint,
`https://tools.service.re8ch.com/tenant-native/mcp`. Available tools and data
depend on your account, organization membership, and roles.

## What the MCP server can do

Depending on the services enabled for your organization and your permissions,
the server's tools can:

- **Send messages** to recipients through connected services.
- **Publish content** to a selected destination where others may see it.
- **Delete resources**, including database instances. Deletion may permanently
  remove stored data.
- **Change access** by granting or revoking permissions for a resource.

The plugin cannot make payments. Before taking any of these actions, check the
organization, the target and the intended effect, and ask for clarification if
the recipient, audience, resource or permission change is unclear.

## Data and privacy

When you invoke a tool, Claude sends the tool name and arguments needed for
that request to RE8CH. RE8CH returns the authorized result to Claude. The
connection also processes account identity, organization membership, session,
usage, and security records needed to provide and protect the service. Do not
include passwords, private keys, or unrelated personal information in tool
arguments. See the [RE8CH privacy notice](https://re8ch.github.io/tool-distribution/privacy.html)
for details about processing and retention.

Installing the plugin does not grant additional RE8CH permissions. Sign in
with your own RE8CH account to use the capabilities already assigned to it.

## Installation

```sh
/plugin install re8ch-tenant --marketplace re8ch/tool-distribution
```
