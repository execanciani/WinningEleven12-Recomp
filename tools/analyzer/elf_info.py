#!/usr/bin/env python3
"""Validate and describe a 32-bit ELF without third-party packages."""

from __future__ import annotations

import argparse
import hashlib
import json
import struct
from pathlib import Path


ELF_HEADER = "16sHHIIIIIHHHHHH"
PROGRAM_HEADER = "IIIIIIII"
SECTION_HEADER = "IIIIIIIIII"
PT_NAMES = {0: "NULL", 1: "LOAD", 2: "DYNAMIC", 3: "INTERP", 4: "NOTE", 6: "PHDR"}
SH_NAMES = {
    0: "NULL", 1: "PROGBITS", 2: "SYMTAB", 3: "STRTAB", 4: "RELA",
    8: "NOBITS", 9: "REL", 11: "DYNSYM",
}


def checked_slice(data: bytes, offset: int, size: int, label: str) -> bytes:
    if offset < 0 or size < 0 or offset + size > len(data):
        raise ValueError(f"{label} extends outside the file")
    return data[offset : offset + size]


def c_string(table: bytes, offset: int) -> str:
    if offset < 0 or offset >= len(table):
        return f"<bad-name-offset:{offset}>"
    return table[offset : table.find(b"\0", offset) if b"\0" in table[offset:] else len(table)].decode(
        "ascii", errors="replace"
    )


def analyze(path: Path) -> dict:
    data = path.read_bytes()
    minimum = struct.calcsize("<" + ELF_HEADER)
    if len(data) < minimum or data[:4] != b"\x7fELF":
        raise ValueError("not an ELF file")
    if data[4] != 1:
        raise ValueError(f"unsupported ELF class {data[4]} (expected ELF32)")
    if data[5] not in (1, 2):
        raise ValueError(f"unsupported ELF byte order {data[5]}")
    endian = "<" if data[5] == 1 else ">"
    values = struct.unpack(endian + ELF_HEADER, checked_slice(data, 0, minimum, "ELF header"))
    (
        ident, e_type, machine, version, entry, phoff, shoff, flags, ehsize,
        phentsize, phnum, shentsize, shnum, shstrndx,
    ) = values
    if ehsize < minimum:
        raise ValueError("ELF header reports an invalid size")

    programs = []
    expected_ph = struct.calcsize(endian + PROGRAM_HEADER)
    if phnum and phentsize < expected_ph:
        raise ValueError("program header entry is too small")
    for index in range(phnum):
        offset = phoff + index * phentsize
        row = struct.unpack(endian + PROGRAM_HEADER, checked_slice(data, offset, expected_ph, "program header"))
        p_type, p_offset, vaddr, paddr, file_size, mem_size, p_flags, align = row
        checked_slice(data, p_offset, file_size, f"program segment {index}")
        programs.append({
            "index": index, "type": PT_NAMES.get(p_type, hex(p_type)), "offset": p_offset,
            "virtual_address": f"0x{vaddr:08X}", "physical_address": f"0x{paddr:08X}",
            "file_size": file_size, "memory_size": mem_size, "flags": p_flags, "alignment": align,
        })

    raw_sections = []
    expected_sh = struct.calcsize(endian + SECTION_HEADER)
    if shnum and shentsize < expected_sh:
        raise ValueError("section header entry is too small")
    for index in range(shnum):
        offset = shoff + index * shentsize
        row = struct.unpack(endian + SECTION_HEADER, checked_slice(data, offset, expected_sh, "section header"))
        raw_sections.append(row)
    names = b""
    if raw_sections and shstrndx < len(raw_sections):
        name_section = raw_sections[shstrndx]
        names = checked_slice(data, name_section[4], name_section[5], "section name table")
    sections = []
    for index, row in enumerate(raw_sections):
        name, sh_type, sh_flags, address, offset, size, link, info, align, entry_size = row
        if sh_type != 8:
            checked_slice(data, offset, size, f"section {index}")
        sections.append({
            "index": index, "name": c_string(names, name) if names else "",
            "type": SH_NAMES.get(sh_type, hex(sh_type)), "address": f"0x{address:08X}",
            "offset": offset, "size": size, "flags": sh_flags, "link": link,
            "info": info, "alignment": align, "entry_size": entry_size,
        })

    return {
        "path": str(path), "sha256": hashlib.sha256(data).hexdigest().upper(), "size": len(data),
        "class": "ELF32", "endianness": "little" if endian == "<" else "big",
        "type": e_type, "machine": machine, "machine_name": "MIPS" if machine == 8 else "unknown",
        "version": version, "entry_point": f"0x{entry:08X}", "flags": f"0x{flags:08X}",
        "program_headers": programs, "sections": sections,
        "symbol_tables": [
            s["name"] for s in sections
            if s["type"] in ("SYMTAB", "DYNSYM") and s["size"] > 0
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("elf", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        report = analyze(args.elf)
    except (OSError, ValueError, struct.error) as error:
        parser.error(str(error))
    rendered = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

