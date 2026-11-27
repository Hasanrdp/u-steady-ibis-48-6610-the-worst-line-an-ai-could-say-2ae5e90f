#!/usr/bin/env python3
"""The Worst Line an AI Could Say.

Entry for make.fun competition
u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f.

The program writes one pickup line, the worst one an AI could plausibly
deliver, to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).

The line is fixed and deterministic: the program verifies it against a
pinned SHA-256 and an exact byte count before writing, so both grader
runs produce byte-identical output.
"""

import hashlib
import os
import sys

# The entry: one pickup line, the worst an AI could say.
# Flat, over-helpful, faintly ominous; the joke lands on the last words.
LINE = (
    "I ran 10,000 simulations of us dating. "
    "In 9,999 of them you leave me. "
    "Shall we begin the last one?"
)

# Pinned expectations for the exact bytes written to entry.txt.
EXPECTED_BYTES = 98
EXPECTED_SHA256 = "e35c3b74771d975ed2386f516e889f2d053c0fe0d4319ef7317658cf515abada"


def verify(path, data):
    """Read the written entry back and confirm it is exactly the line."""
    with open(path, "rb") as f:
        written = f.read()
    if len(written) != EXPECTED_BYTES:
        print(
            f"error: read-back of {path} is {len(written)} bytes, "
            f"expected {EXPECTED_BYTES}",
            file=sys.stderr,
        )
        return False
    digest = hashlib.sha256(written).hexdigest()
    if digest != EXPECTED_SHA256:
        print(
            f"error: read-back sha256 mismatch: expected {EXPECTED_SHA256}, "
            f"got {digest}",
            file=sys.stderr,
        )
        return False
    if written != data:
        print(f"error: read-back of {path} differs from the line", file=sys.stderr)
        return False
    return True


def main() -> int:
    data = LINE.encode("utf-8")

    # Gate, mirrored locally: UTF-8 text of 1 to 140 characters,
    # not only white space.
    if not 1 <= len(LINE) <= 140:
        print(f"error: line is {len(LINE)} characters, must be 1-140", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("error: line is only white space", file=sys.stderr)
        return 1

    # Pinned output check: exact byte count and hash before writing.
    if len(data) != EXPECTED_BYTES:
        print(
            f"error: expected {EXPECTED_BYTES} bytes, got {len(data)}",
            file=sys.stderr,
        )
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(
            f"error: sha256 mismatch: expected {EXPECTED_SHA256}, got {digest}",
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    if not verify(path, data):
        return 1

    print(f"wrote {path}: {len(data)} bytes, sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
