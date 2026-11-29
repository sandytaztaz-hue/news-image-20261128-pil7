#!/usr/bin/env python3
"""Launcher for the Sum 28 news-image entry.

Copies entry.png into the output folder named by the platform's
environment variable, then verifies the copy's fingerprint matches the
original and fails loudly otherwise. Standard library only; no network,
no clock, no files outside this repository.
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    out = (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "output"
    )
    os.makedirs(out, exist_ok=True)
    dst = os.path.join(out, "entry.png")
    if not os.path.isfile(SRC):
        print("FATAL: entry.png missing from repository", file=sys.stderr)
        sys.exit(1)
    if os.path.getsize(SRC) == 0:
        print("FATAL: entry.png is empty (zero bytes)", file=sys.stderr)
        sys.exit(1)
    want = sha256(SRC)
    shutil.copyfile(SRC, dst)
    got = sha256(dst)
    if got != want:
        print(
            "FATAL: fingerprint mismatch: copy %s != original %s"
            % (got, want),
            file=sys.stderr,
        )
        sys.exit(1)
    print("entry.png -> %s (sha256 %s)" % (dst, got))


if __name__ == "__main__":
    main()
