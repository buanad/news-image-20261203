#!/usr/bin/env python3
"""main.py — entry program for make.fun bounty news-image-20261203.

Stdlib only. Copies the bundled entry.png byte-for-byte to
/output/entry.png (or $OUTPUT_DIR/entry.png when set, for testing),
then verifies the copy: PNG signature, byte size and SHA-256 must
match the source exactly, or the program fails loudly.
The output directory is only ever created (mkdir parents, exist_ok);
it is never removed or emptied by this program.
"""
import hashlib
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
OUT_DIR = Path(os.environ.get("OUTPUT_DIR", "/output"))
DST = OUT_DIR / "entry.png"

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    src_bytes = SRC.read_bytes()
    if src_bytes[:8] != PNG_SIGNATURE:
        raise SystemExit("source entry.png is not a valid PNG "
                         "(bad signature)")
    src_sha = hashlib.sha256(src_bytes).hexdigest()

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, DST)

    dst_bytes = DST.read_bytes()
    if dst_bytes[:8] != PNG_SIGNATURE:
        raise SystemExit("copied entry.png is not a valid PNG "
                         "(bad signature)")
    if len(dst_bytes) != len(src_bytes):
        raise SystemExit(
            f"size mismatch after copy: source {len(src_bytes)} bytes, "
            f"destination {len(dst_bytes)} bytes")
    dst_sha = hashlib.sha256(dst_bytes).hexdigest()
    if dst_sha != src_sha:
        raise SystemExit(
            f"SHA-256 mismatch after copy: source {src_sha}, "
            f"destination {dst_sha}")
    print(f"copied {SRC} -> {DST} ({len(dst_bytes)} bytes, "
          f"sha256 {dst_sha}, PNG signature OK)")


if __name__ == "__main__":
    main()
