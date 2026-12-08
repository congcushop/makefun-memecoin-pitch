#!/usr/bin/env python3
"""Entry for make.fun bounty: One-Line Memecoin Pitch"""
import os

TEXT = "$RENTDUE: the only memecoin backed by your landlord's patience — supply shrinks on the 1st of every month, and the price follows your anxiety."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
