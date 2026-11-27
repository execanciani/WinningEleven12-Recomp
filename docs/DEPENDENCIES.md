# Dependencies

## Selected

- `exoteric33/ps2-native-recomp`, commit `72f40bcf6ab4be361ec0d4f9bc240066522db981`, MIT. Selected because it accepts disc images directly, supports native Windows builds, implements the broad PS2 runtime needed here, performs initial static recompilation plus evidence-driven discovery, and reports multiple commercial games—including Football Kingdom—running without game-specific code.
- Its portable manifest pins LLVM-MinGW 20260908 (clang 23.1.1), CMake 4.4.4, Ninja 1.13.2, Python 3.13.16, MinGit 2.56.0.2 and BusyBox FRP-6075 by URL and SHA-256.

## Evaluated alternative

- `ran-j/PS2Recomp`, evaluated at commit `ccc1655f4fe015b1615eb1a5d63e15acf6d69561`, GPL-3.0. It translates R5900 to C++ and includes a growing runtime, but its documented preferred retail workflow requires a Ghidra function export, and its v0.4 notes explicitly require per-game handling for unimplemented IOP RPC behavior. It remains a useful technical reference but is not the initial integration base.

## Analysis/reference only

- Ghidra: Apache-2.0; not installed yet and not required for the selected first-pass pipeline.
- PCSX2: GPL-3.0; permitted only for differential debugging, never a runtime dependency.

Exact transitive runtime pins are kept in the selected dependency's source and fetch scripts.

