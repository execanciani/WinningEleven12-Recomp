#!/usr/bin/env python3
"""Losslessly wrap an 8-bit binary PPM capture as a PNG for visual QA."""

from __future__ import annotations

import argparse
import struct
import zlib
from pathlib import Path


def token(data: bytes, offset: int) -> tuple[bytes, int]:
    while offset < len(data):
        if data[offset:offset + 1] == b"#":
            offset = data.find(b"\n", offset)
            if offset < 0:
                raise ValueError("unterminated PPM comment")
        elif chr(data[offset]).isspace():
            offset += 1
        else:
            break
    end = offset
    while end < len(data) and not chr(data[end]).isspace() and data[end:end + 1] != b"#":
        end += 1
    if end == offset:
        raise ValueError("missing PPM header token")
    return data[offset:end], end


def chunk(kind: bytes, payload: bytes) -> bytes:
    return struct.pack(">I", len(payload)) + kind + payload + struct.pack(">I", zlib.crc32(kind + payload))


def convert(source: Path, destination: Path) -> None:
    data = source.read_bytes()
    magic, offset = token(data, 0)
    width_raw, offset = token(data, offset)
    height_raw, offset = token(data, offset)
    maximum_raw, offset = token(data, offset)
    if magic != b"P6" or maximum_raw != b"255":
        raise ValueError("only 8-bit binary PPM (P6) is supported")
    width, height = int(width_raw), int(height_raw)
    if width <= 0 or height <= 0:
        raise ValueError("invalid PPM dimensions")
    while offset < len(data) and chr(data[offset]).isspace():
        offset += 1
    pixels = data[offset:]
    if len(pixels) != width * height * 3:
        raise ValueError(f"pixel size mismatch: expected {width * height * 3}, got {len(pixels)}")
    scanlines = b"".join(b"\0" + pixels[y * width * 3:(y + 1) * width * 3] for y in range(height))
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(scanlines, 9))
    png += chunk(b"IEND", b"")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(png)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    try:
        convert(args.source, args.destination)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
