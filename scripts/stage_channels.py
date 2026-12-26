"""Create isolated distribution trees locally. No pushes or marketplace changes."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLAUDE = "d378e8e1cd34f9be4caa9df97736609ae0806fcc"
AGY = "c02e65f0bf922717e97f5d2bb76cca94606304f5"


def git(*args, **opts):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True, **opts).strip()


def marketplace(src, out, client):
    catalog = ".agents/plugins" if client == "codex" else ".cursor-plugin"
    shutil.copytree(src / catalog, out / catalog)
    for item in json.loads((out / catalog / "marketplace.json").read_text())["plugins"]:
        path = item["source"] if client == "cursor" else item["source"]["path"]
        dest = out / path
        keep = {"skills", "assets", "README.md", "LICENSE", f".{client}-plugin"}
        if client == "codex":
            keep.add(".mcp.json")
        for p in (src / path).iterdir():
            if p.name in keep:
                dest.mkdir(parents=True, exist_ok=True)
                if p.is_dir():
                    shutil.copytree(p, dest / p.name)
                else:
                    shutil.copy2(p, dest)
        manifest = json.loads((dest / f".{client}-plugin/plugin.json").read_text())
        if manifest["name"] != item["name"]:
            raise ValueError(path)
        for key in ("skills", "mcpServers", "logo"):
            if key in manifest and not (dest / manifest[key]).exists():
                raise FileNotFoundError((path, manifest[key]))


def stage(tmp):
    src = tmp / "src"
    src.mkdir()
    subprocess.run(["git", "archive", "HEAD", "-o", str(tmp / "src.tar")], cwd=ROOT, check=True)
    subprocess.run(["tar", "-xf", str(tmp / "src.tar"), "-C", str(src)], check=True)
    for script in ("validate_catalog.py", "validate_openai_re8ch.py"):
        subprocess.run([sys.executable, "scripts/" + script], cwd=src, check=True)
    refs = {"claude": CLAUDE}
    git("cat-file", "-e", CLAUDE + "^{commit}")
    for name in ("antigravity", "cursor", "codex", "openai", "workbuddy", "doubao", "coze", "qwen"):
        out = tmp / name
        if name in ("cursor", "codex"):
            marketplace(src, out, name)
        elif name in ("openai", "antigravity", "workbuddy"):
            pattern = "app-*.zip" if name == "openai" else f"re8ch-{name}-*.zip"
            archive, = (src / "dist").glob(pattern)
            with zipfile.ZipFile(archive) as z:
                z.extractall(out)
        else:
            shutil.copytree(src / "distribution" / name / "re8ch", out)
        env = dict(os.environ, GIT_INDEX_FILE=str(tmp / (name + ".index")))
        git("--work-tree=" + str(out), "add", "-f", "--", ".", env=env)
        tree = git("write-tree", env=env)
        if not git("ls-tree", tree):
            raise ValueError(name)
        candidates = ["refs/remotes/origin/release/" + name, "refs/heads/release/" + name,
                      "refs/staging/" + name]
        existing = set(git("for-each-ref", "--format=%(refname)", *candidates).splitlines())
        old = next((git("rev-parse", ref) for ref in candidates if ref in existing), None)
        if not old and name == "antigravity":
            if git("rev-parse", AGY + "^{tree}") != tree:
                raise ValueError("Fetch the current Antigravity release before staging changes")
            old = AGY
        if old and git("rev-parse", old + "^{tree}") == tree:
            refs[name] = old
        else:
            parent = ["-p", old] if old else []
            refs[name] = git("commit-tree", tree, *parent, "-m", f"Stage {name} from {git('rev-parse', 'HEAD')}")
    for name, sha in refs.items():
        git("update-ref", "refs/staging/" + name, sha)
        print(name, sha)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as d:
        stage(Path(d))
