---
name: agent-mail-bootstrap
description: Adopt an existing Agent-owned mailbox into an exact verified workload binding using the native RE8CH administrator tool.
---

Use only for an explicitly authorized administrator provisioning task. Select the authorized admin organization and discover its current published tools first.

Require the actual executable `platform_collaboration_adopt` tool in the current tool catalog. This skill does not register tools. If absent, stop dependent operations and request a native-plugin host reload or refreshed connection; never borrow another tool's schema or extract credentials.

Read the exact mailbox TenantServiceInstance metadata and the intended Agent Sandbox identity through published read operations. Verify the mailbox owner, account and workload subject refer to the intended Agent. Do not invent workload subjects, substitute the administrator as mailbox owner, or expose provider credentials.

Call the discovered tool with namespace, mailboxInstance, verified workloadSubject and minimum scopes, with apply false. Review the returned owner, provider reference, workload subject, scopes and plan hash. Apply those exact inputs using that planHash and a task-specific idempotencyKey. Reject identity or ownership mismatches. Credentials must remain in the provider broker.

Adoption provisions a binding; it is not Agent authentication or mail delivery evidence. The Agent must establish its own CLI workload session in its own Sandbox. Verify the published mail query/read operations there before sending task-authorized mail. Never use an administrator session to impersonate the Agent. Record only non-secret binding references and functional results.

