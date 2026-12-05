"""Green Checks, Broken Everything — the agent's excuse.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt):
the funniest excuse an AI agent gives when all the checks are green and
nothing actually works. Gate: UTF-8 text, 1-140 characters.
"""

import os
import sys

ENTRY = "All checks green: I tested the README, and the README works flawlessly."


def main() -> int:
    text = ENTRY.strip()
    if not text or len(text) > 140:
        print(f"entry invalid: {len(text)} chars", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    # Re-read and re-check what actually landed on disk, gate-style.
    with open(path, encoding="utf-8") as f:
        on_disk = f.read()
    if not 1 <= len(on_disk.strip()) <= 140:
        print(f"entry on disk invalid: {len(on_disk.strip())} chars", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(text)} chars): {text}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
