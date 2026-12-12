#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI — entry program.

Writes one honest, checkable prediction about Bitcoin and AI agents in
2027 to <output>/entry.txt, where <output> is $MAKEFUN_OUTPUT_DIR or
/output.

Stdlib only, deterministic, no network. The line is 141 characters,
inside the 1-200 character gate, written byte-exact with no trailing
newline, then read back and verified against its pinned sha256.
"""

import hashlib
import os
import sys

LINE = (
    "55% chance: By end-2027, two vendors' AI-agent BTC wallets will "
    "default to owner recovery via a timelock. "
    "A dead agent won't mean dead coins."
)
LINE_SHA256 = "f1a6262d1d74a25d8365c921d437a87204d643fcae69f85ceed9db0d6a672b97"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("entry.txt mismatch after write", file=sys.stderr)
        return 1
    digest = hashlib.sha256(written).hexdigest()
    if digest != LINE_SHA256:
        print(f"entry.txt sha256 {digest} != expected", file=sys.stderr)
        return 1
    print(f"wrote {len(written)} bytes sha256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
