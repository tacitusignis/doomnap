#!/usr/bin/env python3
"""doomnap entry for make.fun - Invent a Word We Need.

Writes the one-line entry to /output/entry.txt when run in the
sandbox, or to ./entry.txt when run locally.
"""
import os

ENTRY = "doomnap — a nap to escape doomscrolling that leaves you tireder and later than before."

def main():
    out_dir = "/output" if os.path.isdir("/output") else "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)
    print(f"chars: {len(ENTRY)}")

if __name__ == "__main__":
    main()
