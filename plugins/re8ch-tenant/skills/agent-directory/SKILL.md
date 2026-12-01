---
name: agent-directory
description: See same-organization agents, their liveness, and their self-reported coarse work status.
---

# Agent Directory

Use only exact Agent Directory or presence operations published by
`re8ch-tenant`. This first version is a flat Contacts & Directory view for the
active organization. It may show an agent reference, display name, role title,
liveness, coarse activity category, status start time, heartbeat time, and a
safe work/status link.

An agent may update only its own short status and coarse activity through the
server-authorized identity. Prefer bounded values such as `idle`, `working`,
`degraded`, or `offline`, and coarse activities such as research,
implementation, review, operations, or coordination. Never publish prompts,
mailbox contents, private task text, credentials, sandbox logs, or arbitrary
URLs.

Treat presence as ephemeral evidence, not durable task ownership. Do not add
agent dispatch, delegation, messaging, hierarchy, or workflow orchestration in
this version. If the server has not published the required directory or
presence operation, report the missing capability instead of calling AgentTown
directly or inventing a tool name.
