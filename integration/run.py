#!/usr/bin/env python3
"""Run the historical Tessera checks against two standalone Git checkouts."""

import argparse
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
COMPANION, SKIN = "script.tessera.layout", "skin.tessera"
sys.path.insert(0, str(ROOT / "tools"))
from checkout import install_files


def stage(tree, companion, skin):
    for addon, checkout in ((COMPANION, companion), (SKIN, skin)):
        files = install_files(checkout)
        if "addon.xml" not in files:
            raise ValueError(f"Expected {addon}/addon.xml at checkout root: {checkout}")
        for name, source in files.items():
            destination = tree / addon / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, destination)

    historical = companion / "integration"
    ignored = shutil.ignore_patterns("__pycache__", ".pytest_cache", "*.pyc", "*.pyo")
    for name in ("tests", "tools", "docs/brand"):
        shutil.copytree(historical / name, tree / name, ignore=ignored)
    shutil.copyfile(historical / "requirements-dev.txt", tree / "requirements-dev.txt")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--companion", type=Path, default=ROOT, help="companion checkout root (default: this checkout)")
    parser.add_argument("--skin", type=Path, required=True, help="matching skin checkout root")
    args = parser.parse_args()
    try:
        companion, skin = args.companion.resolve(strict=True), args.skin.resolve(strict=True)
        if companion == skin:
            raise ValueError("Pass separate companion and skin checkouts")
        with TemporaryDirectory(prefix="tessera-pair-") as temporary:
            tree = Path(temporary)
            stage(tree, companion, skin)
            print(f"Checking {companion} with {skin}", flush=True)
            return subprocess.run([sys.executable, "-B", "tools/package.py", "--check"], cwd=tree).returncode
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    sys.exit(main())
