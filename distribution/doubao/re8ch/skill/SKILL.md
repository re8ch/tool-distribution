---
name: re8ch
description: 使用同一远程 MCP 管理当前 Re8ch 组织获准的服务，并在组织切换后刷新上下文。
---

# Re8ch

先调用 `tenant_organization_context_list` 确认活动组织，再调用
`tenant_self_service_capabilities` 获取该组织当前获准的能力和具体工具。

用户要求切换组织时，只能选择服务端返回的组织。调用
`tenant_organization_context_select` 成功后，立即重新调用
`tenant_self_service_capabilities`，并按需调用 `dynamic_skill_search`；不得沿用旧组织的授权、能力或数据。

将 Kubernetes 和多集群接入表述为 BYOC，将 Grafana 能力表述为 Monitoring 或
Observability，将 Harbor 能力表述为 Runtime Registry。不要创建独立管理员入口。

Agent Directory 只显示活动组织内的在线状态和公开工作摘要。动态 Skill 是已审核的工作流说明，
不是可执行连接器，也不得用于保存凭据。

只读验收顺序：确认组织上下文，读取能力，列出 BYOC 连接，调用
`monitoring_catalog`，再调用 `agent_directory_list`。旧兼容工具仍由同一个远程 MCP 保留；
不要因为本清单突出 V3 入口而删除或重命名服务端工具。
