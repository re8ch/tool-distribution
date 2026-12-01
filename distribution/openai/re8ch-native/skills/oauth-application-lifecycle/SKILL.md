---
name: oauth-application-lifecycle
description: Preview and set an existing active-organization-owned OAuth application to active or suspended using native owner authorization.
---

Use the actual published `oauth_application_lifecycle_set` tool. This skill does not register tools; if absent, refresh the native plugin and verify its executable catalog. Never substitute another tool schema.

Select the authorized application owner organization, read the exact application ID and current lifecycle, and use the current human session. Do not impersonate the owner with an administrator or service identity. Only active or suspended are supported; deleted is terminal.

Preview with applicationId, lifecycle and a task-specific idempotencyKey. Inspect the current owner, current state and planHash. Apply those exact inputs with apply true and the returned planHash. Every apply and replay invokes native membership/management authorization and confirms exact native readback. Return metadata only; never request or emit client secrets, tokens or credentials.

The native lifecycle RPC is state-idempotent, with no durable cross-operation idempotency-key ledger. The wrapper binds the actor, owner organization, application, desired state, key and current state into its plan. A matching two-state replay is permitted only when already at the requested state; it does not authorize changed input, deleted restoration or a different actor. Use a new reviewed plan for any changed intent. Suspension readback does not prove every previously issued bearer token has expired; verify the provider's normal revocation semantics separately when required by the task.
