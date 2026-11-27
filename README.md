# Winning Eleven 12 Plus — native PS2 recompilation experiment

This repository builds a local Windows x86-64 executable from a user-owned PS2 disc image. It uses static recompilation for Emotion Engine code and a native compatibility runtime for the remaining PS2 hardware. It does not use PCSX2 at runtime and does not contain game data.

The supplied image identifies its boot program as `SLPM_663.74` (the Japanese NTSC base executable associated with World Soccer Winning Eleven 10/PES 6). Native rendering verifies that this image presents itself as “WINNING ELEVEN 12 PLUS — SEASON 2008”, with Thai menus and a “By 3G” credit; its full provenance remains unknown.

## Current status

The project now produces `dist/WinningEleven12.exe`. Automated native exploration reaches and renders the main menu and has converged through 3,000 frames. Match play, full input coverage, audio and saves are not yet verified, so this remains an experimental bring-up rather than a playable release. See [PROGRESS.md](PROGRESS.md) for exact evidence.

## Build locally

From Windows PowerShell:

```powershell
powershell -ExecutionPolicy Bypass -File scripts/setup.ps1
powershell -ExecutionPolicy Bypass -File scripts/build.ps1 -NoExplore
powershell -ExecutionPolicy Bypass -File scripts/run.ps1
```

Remove `-NoExplore` after the first native executable works; the full discovery runs find dynamically reached EE/VU entry points and rebuild them ahead of time. Detailed instructions are in [docs/BUILD.md](docs/BUILD.md).

## Legal boundary

`original/`, `extracted/`, `generated/`, saves, and locally linked game executables are ignored. They may contain copyrighted material and must not be redistributed without authorization. Only source code and redistributable dependencies belong in a public repository.

