#!/usr/bin/env python3
"""Verify the transfer snapshot using only the Python standard library."""
import hashlib
import json
from pathlib import Path, PurePosixPath
import sys

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "handoff" / "manifest.json"


def main():
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    failures = []
    seen = set()
    for record in manifest["files"]:
        name = record["path"]
        relative = PurePosixPath(name)
        if (relative.is_absolute() or ".." in relative.parts
                or "\\" in name or ":" in name or name in seen):
            failures.append(f"Unsafe or duplicate manifest path: {name}")
            continue
        seen.add(name)
        path = ROOT.joinpath(*relative.parts)
        if not path.resolve().is_relative_to(ROOT.resolve()) or not path.is_file():
            failures.append(f"Missing or unsafe file: {name}")
            continue
        data = path.read_bytes()
        if len(data) != record["bytes"] or hashlib.sha256(data).hexdigest() != record["sha256"]:
            failures.append(f"Mismatch: {name}")
    if failures:
        print("\n".join(failures))
        return 1
    print(f"PASS: {len(seen)} files match the transfer manifest (size and SHA-256).")
    print("Scope: snapshot integrity only; extra files and later edits are not authenticated.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

