#!/usr/bin/env python3
"""Build the review archive for the public WorkBuddy Re8ch connector."""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "distribution/workbuddy/re8ch-tenant"
OUTPUT = ROOT / "dist/re8ch-workbuddy-1.0.3.zip"


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(OUTPUT, "w", ZIP_DEFLATED) as archive:
        for path in sorted(SOURCE.rglob("*")):
            if path.is_file() and path.name != "README.md":
                archive.write(path, Path("re8ch") / path.relative_to(SOURCE))
    print(OUTPUT)


if __name__ == "__main__":
    main()
