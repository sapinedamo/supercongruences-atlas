#!/usr/bin/env python3
"""Verify the prepared R10 supplement and optionally replay its selected checks.

The supplement is supplied separately by the authors (DOI 10.5281/zenodo.25673406).
No download or extraction is performed here. Running the archived Python scripts
is optional and requires a trusted local working copy.
"""
import argparse
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys

MANIFEST_SHA256 = "d636a920a90aad2a98ba64898bbcd4cc46883c71386434404f4f732571daebbc"
CHECKS = {
    "I": "Paper-I/checks/composition.py",
    "II": "Paper-II/checks/periodic_check.py",
    "III": "Paper-III/checks/coefficient_check.py",
    "IV": "Paper-IV/checks/centre.py",
    "V": "Paper-V/checks/check_local_laws.py",
    "odd37": "Paper-V/checks/odd37/verify37.py",
}


def sha256(path):
    with path.open("rb") as stream:
        digest = hashlib.sha256()
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def verify(root):
    manifest = root / "SHA256SUMS.txt"
    if manifest.is_symlink() or sha256(manifest) != MANIFEST_SHA256:
        raise ValueError("Unexpected R10 manifest; use the prepared R10 edition.")
    seen = set()
    for line in manifest.read_text(encoding="utf-8").splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
        if match is None:
            raise ValueError(f"Invalid manifest line: {line!r}")
        expected, name = match.groups()
        rel = Path(name)
        if rel.is_absolute() or ".." in rel.parts or name in seen:
            raise ValueError(f"Unsafe or duplicate entry: {name}")
        file = root / rel
        if file.resolve() != file or not file.is_file():
            raise ValueError(f"Missing or linked entry: {name}")
        if sha256(file) != expected:
            raise ValueError(f"Digest mismatch: {name}")
        seen.add(name)
    if len(seen) != 327:
        raise ValueError(f"Unexpected manifest length: {len(seen)}")
    print(f"Verified {len(seen)} archived files against the pinned R10 manifest.",
          flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="Extracted supplement directory")
    parser.add_argument("--run", nargs="+", choices=list(CHECKS) + ["all"],
                        help="Opt in to running trusted archived scripts. III requires python-flint.")
    args = parser.parse_args()
    root = args.root.resolve(strict=True)
    try:
        verify(root)
        if args.run:
            selected = list(CHECKS) if "all" in args.run else list(dict.fromkeys(args.run))
            env = dict(os.environ)
            env.pop("PYTHONOPTIMIZE", None)
            for key in selected:
                script = root / CHECKS[key]
                if key == "odd37":
                    print("odd37: verifies archived CPU/GPU logs (and arrays if present), not a new scan.",
                          flush=True)
                print(f"Running {key}: {CHECKS[key]}", flush=True)
                subprocess.run([sys.executable, "-E", "-B", script.name],
                               cwd=script.parent, env=env, check=True)
            print("Selected checks finished; this is not a proof audit.")
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f"R10 check failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
