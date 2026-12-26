"""Build a release plan. Only an explicitly selected, changed channel may advance."""
import argparse
import os
import subprocess
import tempfile
from pathlib import Path

from stage_channels import CLAUDE, ROOT, git, stage

CHANNELS = ("antigravity", "cursor", "codex", "openai", "workbuddy", "doubao", "coze", "qwen")
SOURCE = "prep/platform-release-branches"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--promote", choices=CHANNELS)
    args = parser.parse_args()
    git("fetch", "origin", *[f"refs/heads/{b}:refs/remotes/origin/{b}"
        for b in ("main", SOURCE, "release/claude", *("release/" + n for n in CHANNELS))])
    for ref in ("main", "release/claude"):
        if git("rev-parse", "refs/remotes/origin/" + ref) != CLAUDE:
            raise SystemExit("Claude hold changed. Recheck the directory before proceeding.")
    head = git("rev-parse", "HEAD")
    if args.promote and head != git("rev-parse", "refs/remotes/origin/" + SOURCE):
        raise SystemExit("Only the remote preparation tip is eligible")
    with tempfile.TemporaryDirectory() as tmp:
        stage(Path(tmp))
    lines = ["## Release plan", "", "Claude frozen at " + CLAUDE, ""]
    changes = {}
    for name in CHANNELS:
        branch = "release/" + name
        old = git("rev-parse", "refs/remotes/origin/" + branch)
        new = git("rev-parse", "refs/staging/" + name)
        if old != new:
            if git("rev-parse", new + "^") != old:
                raise SystemExit("Unexpected parent for " + name)
            changes[name] = new
            lines.append(f"- {name} changed — {git('diff', '--shortstat', old, new)}")
        else:
            lines.append(f"- {name} unchanged")
    print("\n".join(lines))
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as out:
            print("\n".join(lines), file=out)
    if args.promote in changes:
        branch = "refs/heads/release/" + args.promote
        new = changes[args.promote]
        subprocess.run(["git", "push", "origin", new + ":" + branch], cwd=ROOT, check=True)
        if git("ls-remote", "origin", branch).split()[0] != new:
            raise SystemExit("Remote verification failed")


if __name__ == "__main__":
    main()
