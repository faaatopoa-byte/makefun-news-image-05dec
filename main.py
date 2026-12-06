"""Entry program for the make.fun news-image-20261205 bounty.

The artwork (a one-page front page of Saturday 5 December 2026) was
drawn ahead of time and ships next to this file as entry.png. This
program validates that PNG and writes it, byte for byte, to the output
directory the grader points at. It uses only the Python standard
library, touches no network, and produces identical output on every
run because the input bytes never change.
"""

import os
import struct
import sys
import zlib

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def fail(message):
    print(f"entry: {message}", file=sys.stderr)
    return 1


def read_chunks(data):
    """Walk the PNG chunk list, verifying each chunk CRC."""
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("missing PNG signature")
    pos = len(PNG_SIGNATURE)
    chunks = []
    while pos < len(data):
        if pos + 8 > len(data):
            raise ValueError("truncated chunk header")
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        kind = data[pos + 4:pos + 8]
        end = pos + 8 + length
        if end + 4 > len(data):
            raise ValueError(f"chunk {kind!r} overruns the file")
        body = data[pos + 8:end]
        stored_crc = struct.unpack(">I", data[end:end + 4])[0]
        if zlib.crc32(kind + body) & 0xFFFFFFFF != stored_crc:
            raise ValueError(f"CRC mismatch in chunk {kind!r}")
        chunks.append((kind, body))
        pos = end + 4
        if kind == b"IEND":
            break
    return chunks


def validate_png(data):
    if len(data) > 1024 * 1024:
        raise ValueError(f"file is {len(data)} bytes, over the 1 MiB limit")
    chunks = read_chunks(data)
    kinds = [kind for kind, _ in chunks]
    if not kinds or kinds[0] != b"IHDR":
        raise ValueError("first chunk is not IHDR")
    if kinds[-1] != b"IEND":
        raise ValueError("last chunk is not IEND")
    if b"IDAT" not in kinds:
        raise ValueError("no IDAT chunk present")
    width, height = struct.unpack(">II", chunks[0][1][:8])
    if (width, height) != (1024, 1024):
        raise ValueError(f"image is {width}x{height}, expected 1024x1024")


def main():
    if not os.path.isfile(SOURCE):
        return fail(f"source image not found: {SOURCE}")
    with open(SOURCE, "rb") as handle:
        data = handle.read()
    try:
        validate_png(data)
    except ValueError as exc:
        return fail(f"invalid PNG: {exc}")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")

    tmp_path = target + ".tmp"
    with open(tmp_path, "wb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(tmp_path, target)
    print(f"wrote {target} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
