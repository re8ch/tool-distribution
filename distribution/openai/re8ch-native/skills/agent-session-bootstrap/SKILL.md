---
name: agent-session-bootstrap
description: Establish or revoke a private Agent CLI session in an exact approved Cube Sandbox through the published human administrator bootstrap tool.
---

Use for an explicitly authorized administrator task involving an Agent-managed identity. Discover the active organization and the actual executable `platform_agent_session_bootstrap` schema before acting. A skill does not register tools. If the tool is absent, refresh the native plugin connection and verify its executable tool catalog; do not reuse another operation's schema.

Read the Agent identity and exact Ready Sandbox service instance through published metadata operations. Bind the exact userId, expectedEmail, organizationRef, runtimeUID and providerSandboxId to that instance. Confirm agentManaged from the authoritative identity record. Never substitute an administrator identity, invent a runtime UID, or resume/delete an unrelated Sandbox.

Use loginMethod from the discovered schema; one-time-link requires a confirmed, never-signed-in managed account with no active session or refresh token. Never reset an existing password. Preview the exact request first. Review its target, custody state, expiry and planHash, then apply the same inputs and planHash with a unique task idempotencyKey. Use the current published revoke action when revocation is requested. Reject changes in ownership, Ready state, runtime UID, provider Sandbox ID, email or expiry.

The server forwards the administrator's normal authenticated session to the bounded UserHub bootstrap authority; native GoTrue remains the Agent session issuer. Session material must be sealed directly into the approved private Sandbox custody sink. Tool results contain metadata only: state, planHash, custodyRef and expiresAt. Never request, print, copy or reconstruct access/refresh tokens, passwords, session files or private material. Never place them in shell arguments, environment, responses or logs.

After bootstrap, test login and authorized operations from the Agent's own Sandbox CLI using the private custody reference. Keep status evidence non-secret. A saved custody record is not functional authentication or mail delivery evidence. Send mail only within the recipients and purpose explicitly authorized by the current user task.
