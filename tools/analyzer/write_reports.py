#!/usr/bin/env python3
"""Turn repeatable analyzer outputs into the three project evidence reports."""

from __future__ import annotations

import argparse
import collections
import datetime as dt
import hashlib
import json
import re
from pathlib import Path


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest().upper()


def parse_listing(path: Path) -> list[dict]:
    files = []
    for raw in path.read_text(encoding="utf-8-sig").splitlines():
        parts = raw.split(maxsplit=3)
        if len(parts) != 4:
            continue
        layer, sector, size, name = parts
        files.append({"layer": int(layer), "sector": int(sector), "size": int(size), "name": name})
    return files


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--image", type=Path, required=True)
    parser.add_argument("--system", type=Path, required=True)
    parser.add_argument("--listing", type=Path, required=True)
    parser.add_argument("--elf-json", type=Path, required=True)
    parser.add_argument("--docs", type=Path, required=True)
    args = parser.parse_args()
    now = dt.datetime.now().astimezone().isoformat(timespec="seconds")
    system = args.system.read_text(encoding="ascii", errors="replace")
    boot = re.search(r"(?im)^\s*BOOT2\s*=\s*(\S+)", system)
    vmode = re.search(r"(?im)^\s*VMODE\s*=\s*(\S+)", system)
    version = re.search(r"(?im)^\s*VER\s*=\s*(\S+)", system)
    serial_match = re.search(r"([A-Z]{4})[_-](\d{3})\.(\d{2})", boot.group(1) if boot else "")
    serial = f"{serial_match.group(1)}-{serial_match.group(2)}{serial_match.group(3)}" if serial_match else "Unknown"
    files = parse_listing(args.listing)
    elf = json.loads(args.elf_json.read_text(encoding="utf-8"))
    extensions = collections.Counter(Path(item["name"]).suffix.upper() or "(none)" for item in files)
    containers = [item for item in files if Path(item["name"]).suffix.upper() in {".AFS", ".PSS"}]
    modules = [item for item in files if Path(item["name"]).suffix.upper() in {".IRX", ".IMG"}]
    args.docs.mkdir(parents=True, exist_ok=True)

    iso_lines = [
        "# ISO analysis", "", f"Generated: `{now}`", "", "## Verified facts", "",
        f"- Image: `{args.image.name}` ({args.image.stat().st_size} bytes)",
        f"- SHA-256: `{sha256(args.image)}`", f"- BOOT2: `{boot.group(1) if boot else 'not found'}`",
        f"- Serial derived from BOOT2: `{serial}`", f"- VMODE: `{vmode.group(1) if vmode else 'not found'}`",
        f"- SYSTEM.CNF version: `{version.group(1) if version else 'not found'}`",
        f"- ISO directory entries inventoried: {len(files)}", f"- IOP IRX/IMG entries: {len(modules)}", "",
        "The serial identifies the original executable family, not the title or provenance of later asset modifications. "
        "The user-facing name “Winning Eleven 12 Plus” is therefore recorded as an unverified mod/edition label.", "",
        "## Disc inventory", "", "| Path | Bytes | Start sector |", "|---|---:|---:|",
    ]
    iso_lines += [f"| `{item['name']}` | {item['size']} | {item['sector']} |" for item in files]
    (args.docs / "ISO_ANALYSIS.md").write_text("\n".join(iso_lines) + "\n", encoding="utf-8")

    exe_lines = [
        "# Executable analysis", "", f"Generated: `{now}`", "", "## ELF header", "",
        f"- File: `{Path(elf['path']).name}`", f"- SHA-256: `{elf['sha256']}`", f"- Size: {elf['size']} bytes",
        f"- Format: {elf['class']}, {elf['endianness']}-endian", f"- Machine: {elf['machine_name']} (`{elf['machine']}`)",
        f"- Entry point: `{elf['entry_point']}`", f"- ELF flags: `{elf['flags']}`",
        f"- Symbol tables: {', '.join(elf['symbol_tables']) if elf['symbol_tables'] else 'none (stripped executable)' }", "",
        "## Loadable segments", "", "| # | Type | Virtual address | File bytes | Memory bytes | Flags |", "|---:|---|---|---:|---:|---:|",
    ]
    exe_lines += [f"| {p['index']} | {p['type']} | `{p['virtual_address']}` | {p['file_size']} | {p['memory_size']} | {p['flags']} |" for p in elf["program_headers"]]
    exe_lines += ["", "## Sections", "", "| # | Name | Type | Address | Bytes |", "|---:|---|---|---|---:|"]
    exe_lines += [f"| {s['index']} | `{s['name']}` | {s['type']} | `{s['address']}` | {s['size']} |" for s in elf["sections"]]
    exe_lines += ["", "Function boundaries and indirect targets are not claimed here; they require the recompilation/discovery pass and runtime evidence."]
    (args.docs / "EXECUTABLE_ANALYSIS.md").write_text("\n".join(exe_lines) + "\n", encoding="utf-8")

    asset_lines = [
        "# Asset formats", "", f"Generated: `{now}`", "", "## Evidence from filenames", "",
        "| Extension | Files |", "|---|---:|",
    ]
    asset_lines += [f"| `{extension}` | {count} |" for extension, count in sorted(extensions.items())]
    asset_lines += ["", "## Large containers and media", "", "| Path | Bytes |", "|---|---:|"]
    asset_lines += [f"| `{item['name']}` | {item['size']} |" for item in containers]
    asset_lines += [
        "", "`.AFS` names provide evidence of CRI AFS containers; `.PSS` provides evidence of a PlayStation Stream file. "
        "Their internal codecs and schemas remain pending binary validation. No format details are inferred solely from extensions.",
    ]
    (args.docs / "ASSET_FORMATS.md").write_text("\n".join(asset_lines) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

