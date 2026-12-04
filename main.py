#!/usr/bin/env python3
"""Publish the drawn front page to /output/entry.png (stdlib only)."""
import os
import shutil
from pathlib import Path


def main():
    source = Path(__file__).resolve().parent / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    destination = out_dir / "entry.png"
    shutil.copyfile(source, destination)
    print(destination)


if __name__ == "__main__":
    main()
