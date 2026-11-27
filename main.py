#!/usr/bin/env python3
"""Moon Answers Back entry runner.

Reads the one-line entry from entry.txt next to this file and writes it
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), verifying
size and sha256 of the written copy.
"""

import hashlib
import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.txt")
    with open(source, "rb") as handle:
        payload = handle.read()

    text = payload.decode("utf-8")
    if text.encode("utf-8") != payload:
        print("entry.txt is not clean UTF-8 text", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 240:
        print(f"entry is {len(text)} characters, gate is 1-240", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "wb") as handle:
        handle.write(payload)

    with open(target, "rb") as handle:
        written = handle.read()
    if written != payload:
        print("written output differs from entry.txt", file=sys.stderr)
        return 1

    digest = hashlib.sha256(written).hexdigest()
    print(f"wrote {target} ({len(written)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
