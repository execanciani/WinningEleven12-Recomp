import importlib.util
import struct
import tempfile
import unittest
from pathlib import Path


MODULE_PATH = Path(__file__).parents[1] / "tools" / "analyzer" / "elf_info.py"
SPEC = importlib.util.spec_from_file_location("elf_info", MODULE_PATH)
elf_info = importlib.util.module_from_spec(SPEC)
assert SPEC.loader
SPEC.loader.exec_module(elf_info)


class ElfInfoTests(unittest.TestCase):
    def test_rejects_non_elf(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "bad.bin"
            path.write_bytes(b"not elf")
            with self.assertRaisesRegex(ValueError, "not an ELF"):
                elf_info.analyze(path)

    def test_reads_minimal_mips_elf32(self):
        ident = b"\x7fELF\x01\x01\x01" + bytes(9)
        header = struct.pack(
            "<16sHHIIIIIHHHHHH", ident, 2, 8, 1, 0x00100000, 52, 0, 0x20924001,
            52, 32, 1, 40, 0, 0,
        )
        program = struct.pack("<IIIIIIII", 1, 84, 0x00100000, 0x00100000, 4, 8, 5, 16)
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "test.elf"
            path.write_bytes(header + program + b"CODE")
            result = elf_info.analyze(path)
            self.assertEqual(result["machine_name"], "MIPS")
            self.assertEqual(result["entry_point"], "0x00100000")
            self.assertEqual(result["program_headers"][0]["memory_size"], 8)
            self.assertEqual(result["symbol_tables"], [])


if __name__ == "__main__":
    unittest.main()
