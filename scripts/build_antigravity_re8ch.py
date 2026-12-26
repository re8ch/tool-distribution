#!/usr/bin/env python3
"""Build the standalone Re8ch Antigravity Marketplace bundle."""

import json
import shutil
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "plugins/re8ch"
ANTIGRAVITY = ROOT / "distribution/antigravity/re8ch"
MANIFEST = ANTIGRAVITY / "plugin.json"
VERSION = json.loads(MANIFEST.read_text())["version"]
OUTPUT = ROOT / "dist" / f"re8ch-antigravity-{VERSION}"
ARCHIVE = OUTPUT.parent / f"{OUTPUT.name}.zip"


def main() -> None:
    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    OUTPUT.mkdir(parents=True)

    shutil.copy2(MANIFEST, OUTPUT / "plugin.json")
    shutil.copy2(ANTIGRAVITY / "mcp_config.json", OUTPUT / "mcp_config.json")
    shutil.copy2(ANTIGRAVITY / "README.md", OUTPUT / "README.md")
    shutil.copy2(SOURCE / "LICENSE", OUTPUT / "LICENSE")
    for directory in ("assets", "skills"):
        shutil.copytree(SOURCE / directory, OUTPUT / directory)

    # Use the native plugin connection name only in the generated skills.
    servers = json.loads((OUTPUT / "mcp_config.json").read_text())["mcpServers"]
    if list(servers) != ["tenant"]:
        raise ValueError("Expected one Re8ch tenant connection")
    for skill in (OUTPUT / "skills").glob("*/SKILL.md"):
        text = skill.read_text().replace("`re8ch-tenant`", "`tenant`")
        skill.write_text(text)

    ARCHIVE.unlink(missing_ok=True)
    with zipfile.ZipFile(ARCHIVE, "w", zipfile.ZIP_DEFLATED) as package:
        for path in sorted(OUTPUT.rglob("*")):
            if path.is_file():
                package.write(path, path.relative_to(OUTPUT))

    print(f"built {ARCHIVE}")


if __name__ == "__main__":
    main()
