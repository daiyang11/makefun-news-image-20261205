#!/usr/bin/env python3
"""Graded entrypoint: copy the pre-rendered news image to the output dir.

Standard library only. The image is produced ahead of time by
generate.py and shipped in output/entry.png next to this script; this
module just hands the grader an exact copy of it.
"""

import hashlib
import os
import sys
import tempfile
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
IMAGE_NAME = "entry.png"


def pick_output_dir(script_dir):
    """Where the grader wants the image.

    $MAKEFUN_OUTPUT_DIR wins when set and non-empty; otherwise /output
    when it exists; otherwise a local output/ next to this script.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        return Path(env_dir)
    if Path("/output").is_dir():
        return Path("/output")
    return script_dir / "output"


def write_and_verify(dest, data):
    """Write data to dest, flush it to disk, then read it back and make
    sure every byte matches. Returns True on success."""
    with open(dest, "wb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    return dest.read_bytes() == data


def main():
    script_dir = Path(__file__).resolve().parent
    source = script_dir / "output" / IMAGE_NAME

    try:
        data = source.read_bytes()
    except OSError as exc:
        print("error: cannot read %s: %s" % (source, exc), file=sys.stderr)
        return 1

    if not data.startswith(PNG_MAGIC):
        print("error: %s is not a PNG file" % source, file=sys.stderr)
        return 1

    out_dir = pick_output_dir(script_dir)
    dest = out_dir / IMAGE_NAME

    # Never clobber the source image itself: if the destination resolves
    # to the same file, fall back to a fresh temporary directory.
    try:
        same = dest.resolve() == source.resolve()
    except OSError:
        same = False
    if same:
        out_dir = Path(tempfile.mkdtemp(prefix="makefun-output-"))
        dest = out_dir / IMAGE_NAME

    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        ok = write_and_verify(dest, data)
    except OSError as exc:
        print("error: cannot write %s: %s" % (dest, exc), file=sys.stderr)
        return 1

    if not ok:
        print(
            "error: bytes written to %s do not match the source" % dest,
            file=sys.stderr,
        )
        return 1

    digest = hashlib.sha256(data).hexdigest()
    print("wrote %d bytes to %s (sha256 %s)" % (len(data), dest, digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
