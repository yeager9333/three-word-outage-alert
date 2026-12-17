#!/usr/bin/env python3
"""Emit the three-word outage alert as entry.txt.

The alert lives in a single constant so the program is self-contained:
running it anywhere reproduces exactly the same one-line entry.
"""

import os
import sys
from pathlib import Path

ALERT = "AI Fixed Prod (now two outages, both confident)\n"


def destination() -> Path:
    """Resolve where entry.txt belongs, honouring the harness override."""
    root = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(root) / "entry.txt"


def main() -> int:
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)

    payload = ALERT.encode("utf-8")
    if not 1 <= len(ALERT.strip()) <= 140:
        print("alert length out of range", file=sys.stderr)
        return 1

    target.write_bytes(payload)
    target.chmod(0o644)

    written = target.read_bytes()
    if written != payload:
        print(f"verification failed: {target} differs from the alert", file=sys.stderr)
        return 1

    print(f"wrote {target} ({len(written)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
