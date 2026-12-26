#!/usr/bin/env python3
"""Validate the public ConnecTool distribution catalog."""

import json
import subprocess
import tempfile
import zipfile
from pathlib import Path

from build_openai_re8ch import APP_ID, VERSION as OPENAI_VERSION

VERSION = "1.0.3"


ROOT = Path(__file__).resolve().parents[1]
CATALOG = json.loads((ROOT / "docs/catalog.json").read_text())
ANTIGRAVITY_VERSION = "1.0.4"
CLAUDE_VERSION = "1.0.7"
CLAUDE_TENANT = ROOT / "plugins/re8ch-tenant"
SHARED_TENANT = ROOT / "plugins/re8ch"
CURSOR_MARKETPLACE = ROOT / ".cursor-plugin/marketplace.json"
COZE_RE8CH = ROOT / "distribution/coze/re8ch"
WORKBUDDY_RE8CH = ROOT / "distribution/workbuddy/re8ch-tenant"
DOUBAO_RE8CH = ROOT / "distribution/doubao/re8ch"
ANTIGRAVITY_RE8CH = ROOT / "distribution/antigravity/re8ch"


def main() -> None:
    if CATALOG.get("schemaVersion") != "2.0":
        raise SystemExit("catalog schemaVersion must be 2.0")
    channels = CATALOG.get("channels", [])
    channel_ids = [item["id"] for item in channels]
    required_channels = {
        "openai-private", "openai-public", "anthropic-custom-connector",
        "anthropic-private-plugin", "anthropic-public", "cursor-team",
        "cursor-public", "antigravity", "workbuddy", "coze-custom",
        "coze-team-store", "doubao",
    }
    if set(channel_ids) != required_channels or len(channel_ids) != len(set(channel_ids)):
        raise SystemExit(f"channel set drifted: {channel_ids}")
    allowed_classes = {"self-service", "official-review", "unavailable"}
    for channel in channels:
        if channel.get("entryClass") not in allowed_classes:
            raise SystemExit(f"{channel['id']}: invalid entryClass")
        if not channel.get("status") or not channel.get("detail"):
            raise SystemExit(f"{channel['id']}: status and detail are required")

    plugins = CATALOG.get("plugins", [])
    plugin_ids = [item["id"] for item in plugins]
    expected_plugins = {
        "re8ch-cloud-platform-tool", "re8ch-cluster-infra-tool",
        "re8ch-agent-orchestra-collab", "re8ch-tenant-admin", "re8ch-pg-admin",
        "re8ch-tenant",
    }
    if set(plugin_ids) != expected_plugins or len(plugin_ids) != len(set(plugin_ids)):
        raise SystemExit(f"plugin set drifted: {plugin_ids}")
    for plugin in plugins:
        mcp = plugin["mcp"]
        if mcp["role"] == "owner" and not mcp.get("url"):
            raise SystemExit(f"{plugin['id']}: owning plugin has no MCP URL")
        if mcp["role"] == "shared" and mcp.get("owner") != "re8ch-cloud-platform-tool":
            raise SystemExit(f"{plugin['id']}: unexpected shared MCP owner")

    claude_manifest = json.loads(
        (CLAUDE_TENANT / ".claude-plugin/plugin.json").read_text()
    )
    claude_mcp = json.loads((CLAUDE_TENANT / ".mcp.json").read_text())
    claude_readme = (CLAUDE_TENANT / "README.md").read_text()
    claude_skill = (CLAUDE_TENANT / "skills/tenant-self-service/SKILL.md").read_text()
    claude_icon = (CLAUDE_TENANT / ".claude-plugin/icon.png").read_bytes()

    if claude_manifest.get("version") != CLAUDE_VERSION:
        raise SystemExit(f"Claude tenant plugin version must be {CLAUDE_VERSION}")
    for source, text in (
        ("README", claude_readme),
        ("manifest", claude_manifest.get("description", "")),
    ):
        for action in ("send messages", "publish content", "delete resources", "change access"):
            if action not in text.lower():
                raise SystemExit(f"Claude tenant {source} must disclose: {action}")
    if claude_manifest.get("displayName") != "Re8ch Tenant":
        raise SystemExit("Claude tenant plugin display name must be Re8ch Tenant")
    claude_server = claude_mcp["mcpServers"]["re8ch-tenant"]
    allowed_claude_server_keys = {"type", "url", "headers", "headersHelper", "oauth"}
    unknown_claude_server_keys = set(claude_server) - allowed_claude_server_keys
    if unknown_claude_server_keys:
        raise SystemExit(
            f"Claude tenant MCP contains unsupported fields: {sorted(unknown_claude_server_keys)}"
        )
    if claude_mcp["mcpServers"]["re8ch-tenant"]["url"] != (
        "https://tools.service.re8ch.com/tenant-native/mcp"
    ):
        raise SystemExit("Claude tenant plugin must use the tenant-native endpoint")
    claude_entries = {path.name for path in CLAUDE_TENANT.iterdir()}
    if claude_entries != {".claude-plugin", ".mcp.json", "LICENSE", "README.md", "skills"}:
        raise SystemExit(f"Claude tenant plugin must stay minimal: {sorted(claude_entries)}")
    claude_skills = {path.parent.name for path in CLAUDE_TENANT.glob("skills/*/SKILL.md")}
    if claude_skills != {"tenant-self-service", "tenant-byoc", "tenant-database", "tenant-observability", "tenant-registry"}:
        raise SystemExit(f"Claude tenant skills drifted: {sorted(claude_skills)}")
    claude_text = claude_readme + "".join(
        path.read_text() for path in CLAUDE_TENANT.glob("skills/*/SKILL.md")
    )
    for forbidden in ("dynamic_skill", "postgres_admin_sql", "ssh-broker", "tenant-plugin/mcp"):
        if forbidden in claude_text:
            raise SystemExit(f"Claude tenant plugin must not reference {forbidden}")
    if "Never accept an organization id, role, or grant override" not in claude_skill:
        raise SystemExit("Claude tenant skill must preserve organization authority boundaries")
    if not claude_icon.startswith(b"\x89PNG\r\n\x1a\n"):
        raise SystemExit("Claude tenant icon must remain a PNG")

    cursor_marketplace = json.loads(CURSOR_MARKETPLACE.read_text())
    if cursor_marketplace.get("name") != "re8ch-tools":
        raise SystemExit("Cursor marketplace must preserve the re8ch-tools name")
    cursor_entries = cursor_marketplace.get("plugins", [])
    if cursor_entries != [{
        "name": "re8ch-tenant",
        "source": "./plugins/re8ch",
        "description": (
            "Discover and use organization-scoped Re8ch services through the "
            "reviewed remote MCP endpoint."
        ),
    }]:
        raise SystemExit("Cursor marketplace must expose only the tenant plugin")
    cursor_manifest = json.loads(
        (SHARED_TENANT / ".cursor-plugin/plugin.json").read_text()
    )
    if cursor_manifest.get("version") != "0.3.1":
        raise SystemExit("Cursor tenant plugin version must be 0.3.1")
    if cursor_manifest.get("displayName") != "Re8ch":
        raise SystemExit("Cursor tenant plugin display name must be Re8ch")
    if cursor_manifest.get("mcpServers") != "./.cursor-plugin/mcp.json":
        raise SystemExit("Cursor tenant plugin must use its provider-specific MCP manifest")
    if cursor_manifest.get("skills") != "./skills/":
        raise SystemExit("Cursor tenant plugin must bundle the reviewed skills")
    if "license" in cursor_manifest:
        raise SystemExit("Cursor manifest must not claim an unapproved open-source license")
    cursor_logo = SHARED_TENANT / cursor_manifest["logo"]
    if not cursor_logo.is_file():
        raise SystemExit("Cursor plugin logo must be bundled")
    cursor_mcp = json.loads(
        (SHARED_TENANT / ".cursor-plugin/mcp.json").read_text()
    )
    if set(cursor_mcp.get("mcpServers", {})) != {"re8ch-tenant"}:
        raise SystemExit("Cursor plugin must expose exactly one Re8ch MCP server")
    cursor_server = cursor_mcp["mcpServers"]["re8ch-tenant"]
    if set(cursor_server) != {"type", "url"}:
        raise SystemExit("Cursor MCP server must contain only type and url")
    if cursor_server != {
        "type": "http",
        "url": "https://tools.service.re8ch.com/tenant-plugin/mcp",
    }:
        raise SystemExit("Cursor MCP server must use the dedicated tenant-plugin endpoint")
    cursor_channels = {channel["id"]: channel for channel in channels}
    if cursor_channels["cursor-public"].get("status") != "blocked-license-review":
        raise SystemExit("Cursor public status must preserve the licensing review gate")
    if "private" in cursor_channels["cursor-public"]["detail"].lower():
        raise SystemExit("Cursor public status must not claim the public repository is private")

    antigravity_manifest = json.loads(
        (ANTIGRAVITY_RE8CH / "plugin.json").read_text()
    )
    antigravity_mcp = json.loads((ANTIGRAVITY_RE8CH / "mcp_config.json").read_text())
    if antigravity_manifest.get("name") != "re8ch":
        raise SystemExit("Antigravity plugin name must be re8ch")
    if antigravity_manifest.get("displayName") != "Re8ch":
        raise SystemExit("Antigravity display name must be Re8ch")
    if antigravity_manifest.get("version") != ANTIGRAVITY_VERSION:
        raise SystemExit(f"Antigravity plugin version must be {ANTIGRAVITY_VERSION}")
    antigravity_server = antigravity_mcp["mcpServers"]["tenant"]
    if antigravity_server.get("url") != "https://tools.service.re8ch.com/tenant-native/mcp":
        raise SystemExit("Antigravity plugin must use the unified tenant endpoint")
    if "oauth" not in antigravity_server:
        raise SystemExit("Antigravity plugin must use browser OAuth")
    antigravity_logo = SHARED_TENANT / antigravity_manifest["logo"]
    if not antigravity_logo.is_file():
        raise SystemExit("Antigravity plugin logo must be bundled")
    subprocess.run(
        ["python3", str(ROOT / "scripts/build_antigravity_re8ch.py")],
        check=True,
        capture_output=True,
        text=True,
    )
    antigravity_archive = ROOT / f"dist/re8ch-antigravity-{ANTIGRAVITY_VERSION}.zip"
    with zipfile.ZipFile(antigravity_archive) as package:
        names = set(package.namelist())
    for required in ("plugin.json", "mcp_config.json", "assets/logo.png"):
        if required not in names:
            raise SystemExit(f"Antigravity bundle is missing {required}")
    for forbidden in (".mcp.json", ".claude-plugin/plugin.json"):
        if forbidden in names:
            raise SystemExit(f"Antigravity bundle contains provider file {forbidden}")

    coze_metadata = json.loads((COZE_RE8CH / "plugin-metadata.json").read_text())
    if coze_metadata.get("version") != VERSION:
        raise SystemExit(f"Coze Re8ch metadata version must be {VERSION}")
    if coze_metadata.get("url") != "https://tools.service.re8ch.com/tenant-native/mcp":
        raise SystemExit("Coze Re8ch metadata must use the unified tenant endpoint")

    workbuddy_metadata = json.loads((WORKBUDDY_RE8CH / "connector-meta.json").read_text())
    if workbuddy_metadata.get("version") != VERSION:
        raise SystemExit(f"WorkBuddy Re8ch metadata version must be {VERSION}")
    if workbuddy_metadata.get("auth_mode") != "server-side":
        raise SystemExit("WorkBuddy Re8ch must use server-side OAuth")
    workbuddy_auth = workbuddy_metadata.get("server_auth", {})
    if workbuddy_auth.get("auth_type") != "mcp_oauth":
        raise SystemExit("WorkBuddy Re8ch must use MCP OAuth dynamic registration")
    workbuddy_server = workbuddy_auth.get("data", {}).get("mcp_oauth", {}).get("server_url")
    if workbuddy_server != "https://tools.service.re8ch.com/tenant-native/mcp":
        raise SystemExit("WorkBuddy OAuth discovery must use the unified tenant endpoint")
    subprocess.run(
        ["python3", str(ROOT / "scripts/build_workbuddy_re8ch.py")],
        check=True,
        capture_output=True,
        text=True,
    )
    workbuddy_archive = ROOT / f"dist/re8ch-workbuddy-{VERSION}.zip"
    with zipfile.ZipFile(workbuddy_archive) as package:
        workbuddy_names = set(package.namelist())
    for required in (
        "re8ch/connector-meta.json", "re8ch/mcp.json", "re8ch/icon.png"
    ):
        if required not in workbuddy_names:
            raise SystemExit(f"WorkBuddy bundle is missing {required}")

    doubao_metadata = json.loads((DOUBAO_RE8CH / "plugin-metadata.json").read_text())
    if doubao_metadata.get("version") != VERSION:
        raise SystemExit(f"Doubao Re8ch metadata version must be {VERSION}")
    if doubao_metadata.get("mcp_url") != (
        "https://tools.service.re8ch.com/tenant-native/doubao/mcp"
    ):
        raise SystemExit("Doubao Re8ch metadata must use the tenant-aware adapter")
    doubao_icon = DOUBAO_RE8CH / doubao_metadata["icon"]
    if not doubao_icon.is_file():
        raise SystemExit("Doubao Re8ch icon must be bundled")
    if doubao_icon.suffix.lower() != ".jpg":
        raise SystemExit("Doubao Re8ch icon must be an opaque JPEG")
    doubao_manifest = (DOUBAO_RE8CH / "manifest.yaml").read_text()
    doubao_package = json.loads((DOUBAO_RE8CH / "package.json").read_text())
    doubao_skill = (DOUBAO_RE8CH / "skill/SKILL.md").read_text()
    doubao_config = (DOUBAO_RE8CH / "src/app.config.ts").read_text()
    doubao_widget = (
        DOUBAO_RE8CH / "src/widgets/organization-summary/index.tsx"
    ).read_text()
    for required in (
        "manifest_version: 2",
        "app_key: db_app_9kIh7uE",
        "end_point: https://tools.service.re8ch.com/tenant-native/doubao/mcp",
        "protocol: Streamable",
        "fetch_token_url: https://tools.service.re8ch.com/tenant-native/doubao/auth/fetch-token",
        "refresh_token_url: https://tools.service.re8ch.com/tenant-native/doubao/auth/refresh-token",
        "delete_userinfo_url: https://tools.service.re8ch.com/tenant-native/doubao/auth/delete-userinfo",
        "login_type: normal",
        "tenant_organization_context_list:",
        "tenant_organization_context_select:",
        "tenant_self_service_capabilities:",
        "byoc_connection_list:",
        "monitoring_catalog:",
        "agent_directory_list:",
        "dynamic_skill_search:",
    ):
        if required not in doubao_manifest:
            raise SystemExit(f"Doubao manifest is missing {required}")
    if doubao_package.get("version") != VERSION:
        raise SystemExit(f"Doubao cloud build package version must be {VERSION}")
    if doubao_package.get("scripts", {}).get("build:release") != (
        f"dbx build --release {VERSION}"
    ):
        raise SystemExit("Doubao release build command must remain version-aligned")
    for required in (
        "tenant_organization_context_select",
        "tenant_self_service_capabilities",
        "dynamic_skill_search",
        "Agent Directory",
    ):
        if required not in doubao_skill:
            raise SystemExit(f"Doubao skill is missing organization contract: {required}")
    if "appId: 'db_app_9kIh7uE'" not in doubao_config:
        raise SystemExit("Doubao app config must use the registered draft AppID")
    if "useViewData" not in doubao_widget:
        raise SystemExit("Doubao Widget must consume platform-provided view data")

    subprocess.run(["python3", str(ROOT / "scripts/build_openai_re8ch.py")], check=True, capture_output=True, text=True)
    archive = ROOT / f"dist/{APP_ID}-{OPENAI_VERSION}.zip"
    with tempfile.TemporaryDirectory() as temporary, zipfile.ZipFile(archive) as package:
        package.extractall(temporary)
        package_root = Path(temporary)
        openai_manifest = json.loads((package_root / "plugin.json").read_text())
        openai_mcp = json.loads((package_root / "mcp.json").read_text())
        self_service = (package_root / "skills/tenant-self-service/SKILL.md").read_text()
        organization = (package_root / "skills/organization-context/SKILL.md").read_text()
        directory = (package_root / "skills/agent-directory/SKILL.md").read_text()
    if openai_manifest.get("version") != OPENAI_VERSION:
        raise SystemExit(f"OpenAI Re8ch package version must be {OPENAI_VERSION}")
    if set(openai_mcp["mcpServers"]) != {"re8ch-tenant"}:
        raise SystemExit("OpenAI Re8ch package must use only the unified tenant MCP")
    if openai_mcp["mcpServers"]["re8ch-tenant"]["url"] != (
        "https://tools.service.re8ch.com/tenant-native/mcp"
    ):
        raise SystemExit("OpenAI Re8ch package must use the unified tenant endpoint")
    if "review" not in openai_mcp["mcpServers"]["re8ch-tenant"].get("extensions", {}).get("com.openai", {}):
        raise SystemExit("OpenAI review cases must be declared inside the single MCP server")
    encoded = json.dumps(openai_manifest, ensure_ascii=False) + self_service + organization + directory
    for retired in ("re8ch-cloud-platform-tool", "re8ch-cloud-observe", "re8ch-platform-operate"):
        if retired in json.dumps(openai_mcp):
            raise SystemExit(f"OpenAI package still contains legacy MCP {retired}")
    for retired_term in ("platform_kubectl_exec", "platform_kubernetes_resource_read", "Admin Meta-tenant"):
        if retired_term in encoded:
            raise SystemExit(f"OpenAI package still presents a separate administrator surface: {retired_term}")
    for required in ("BYOC", "Runtime Registry", "Observability", "dynamic skills", "Agent Directory"):
        if required not in encoded:
            raise SystemExit(f"OpenAI package is missing v3 concept: {required}")

    print("catalog validation passed: channels and plugin ownership are complete")


if __name__ == "__main__":
    main()
