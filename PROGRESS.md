# Progress

Last updated: 2026-11-26 (America/Buenos_Aires)

## Current phase

Phase 3 — menus and input (initial menu rendering reached; navigation and gameplay pending).

## Completed and verified

- Found the user-supplied `original/WE 12 Plus.iso` (1,569,128,448 bytes).
- SHA-256 verified as `C3CCEE892D33E18C892CD35CFD87861312E34B2C1646A0238F352BF907C1FA24`.
- Parsed `SYSTEM.CNF`: `BOOT2=cdrom0:\SLPM_663.74;1`, `VER=1.02`, `VMODE=NTSC`.
- Extracted the 2,926,456-byte boot ELF; SHA-256 `9A55CE80AB1A956D81967ED9722FAD57BAF1DFDD31A9E567973EAD81B6824193`.
- Extracted 13 IRX modules plus `IOPRP300.IMG` using the selected runtime's ISO reader.
- Inventoried 25 disc files, including four large AFS containers and one PSS video.
- Evaluated both requested recompilers and pinned `ps2-native-recomp` commit `72f40bcf6ab4be361ec0d4f9bc240066522db981`.
- Added safe analysis/extraction/build scripts and ELF analyzer unit tests.
- Compiled the selected runtime's EE/VU translators and native runtime with portable LLVM-MinGW 23.1.1.
- Statically translated the game and converged an exploration sequence to 380 generated C++ units.
- Linked and packaged `dist/WinningEleven12.exe` (62,182,400 bytes; SHA-256 `56B595C9AEC2E6DC72E0C2E1E31D3F490CFAFB6490D7FE1B776F1CDE3EB8E632`).
- Verified native Direct3D 12 initialization on Intel UHD Graphics, IOP reboot, IRX loading, AFS access and GS rendering.
- Verified original rendered screens: memory-card dialogs, JFA/JFA.MAX logos, adidas/Teamgeist notice and the “WINNING ELEVEN 12 PLUS — SEASON 2008” main menu.
- Converged two consecutive automated runs through 3,000 frames with no missing EE entry points or uncaptured code windows; the final run executed 14,749,552,977 EE cycles and drew 771,482 GS primitives.
- Re-ran the packaged executable for 300 frames successfully and ran both project unit tests successfully.

## In progress

- Interactive menu navigation and controller/keyboard verification.
- Expanding discovery coverage beyond the deterministic boot/menu sequence.

## Pending

- Reach team selection and start/finish a match.
- Functional verification of audio, saves, controllers and every game mode.

## Known blockers/errors

- The workspace path is long; upstream warns that deep generated paths can encounter legacy Windows path limits.
- The menu visually verifies the “Winning Eleven 12 Plus / Season 2008 / By 3G” label, but exact distribution provenance is not established. The serial identifies the WE10/PES6 base family.
- VU programs were not recorded by headless exploration; the runtime interprets/compiles them dynamically. This path requires windowed gameplay coverage and performance testing.

## Tests executed

- Upstream ISO reader `info`, `list` and selective `extract`: passed.
- SHA-256 calculation for ISO and ELF: passed.
- ELF analyzer unit tests: 2 passed.
- Native translation/link: passed (380 generated units).
- Incremental exploration: converged through 3,000 frames on two consecutive rounds.
- Packaged executable smoke test: passed for 300 headless frames.
- Visual QA: main menu verified from native framebuffer captures.

## Last successful build

2026-11-26 22:55 ART. `dist/WinningEleven12.exe`, SHA-256 `56B595C9AEC2E6DC72E0C2E1E31D3F490CFAFB6490D7FE1B776F1CDE3EB8E632`.

## Next concrete objective

Run windowed with keyboard/controller, verify menu navigation and create a deterministic input sequence that reaches team selection; then extend exploration and regression evidence to the first match.

