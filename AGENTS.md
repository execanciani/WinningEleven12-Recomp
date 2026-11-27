# Permanent project instructions

## Goal and current architecture

Build a native Windows x86-64 port from a user-owned Winning Eleven PS2 disc image. The selected base is `ps2-native-recomp` at commit `72f40bcf6ab4be361ec0d4f9bc240066522db981` (MIT). It statically translates EE code to C++ and provides the compatibility runtime. Do not replace original game logic, physics or AI.

## Start every session

1. Read `PROGRESS.md`, `ROADMAP.md`, `docs/KNOWN_ISSUES.md` and `docs/DECISIONS.md`.
2. Inspect working-tree changes and preserve user work.
3. Run `scripts/diagnose.ps1` and choose the next concrete unblocked item.
4. Distinguish implemented, compiled, tested and verified claims.

## Safety and evidence

- Never commit or distribute ISO/BIN images, extracted ELF/IRX/data, generated proprietary game code, memory cards, or locally linked game executables.
- Never download a commercial game or BIOS. A BIOS is not required by the selected runtime.
- Treat the label “Winning Eleven 12 Plus” as an unverified mod name. The verified boot executable is `SLPM_663.74`; do not infer mod contents from its filename.
- Do not invent addresses, functions, formats or compatibility results. Record an address only with static or runtime evidence and a confidence level.
- PCSX2 may be used only as a behavioral reference, never as a shipped runtime or launcher.
- Fix reusable compatibility defects in the runtime or reproducible patch pipeline. Do not hand-edit generated C++ in bulk.
- Do not push, publish, install global software, modify system settings or delete user material without explicit authorization.

## Commands

- Analyze/extract: `powershell -ExecutionPolicy Bypass -File scripts/analyze.ps1`
- Toolchain/runtime setup: `powershell -ExecutionPolicy Bypass -File scripts/setup.ps1`
- Fast first build: `powershell -ExecutionPolicy Bypass -File scripts/build.ps1 -NoExplore`
- Full discovery build: `powershell -ExecutionPolicy Bypass -File scripts/build.ps1`
- Tests: `powershell -ExecutionPolicy Bypass -File scripts/test.ps1`
- Run: `powershell -ExecutionPolicy Bypass -File scripts/run.ps1`

Update `PROGRESS.md`, `CHANGELOG.md` and relevant docs after each verified milestone or blocker.

