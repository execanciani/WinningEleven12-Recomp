# Build guide

Requirements are Windows 10/11 x64, PowerShell, Internet access for initial open-source tool downloads, and a legally dumped disc image under `original/`. No PS2 BIOS or PCSX2 installation is required.

Run:

```powershell
powershell -ExecutionPolicy Bypass -File scripts/setup.ps1
powershell -ExecutionPolicy Bypass -File scripts/analyze.ps1
powershell -ExecutionPolicy Bypass -File scripts/configure.ps1
powershell -ExecutionPolicy Bypass -File scripts/build.ps1 -NoExplore
powershell -ExecutionPolicy Bypass -File scripts/test.ps1
powershell -ExecutionPolicy Bypass -File scripts/run.ps1
```

The first setup downloads pinned portable build tools and upstream native runtime dependencies. `-NoExplore` produces the fastest first diagnostic build. A later `scripts/build.ps1` without that switch performs headless exploration (default 3,600 frames, up to eight rounds), records dynamically reached code/VU programs and rebuilds.

The local executable is staged as `dist/WinningEleven12.exe`; `scripts/run.ps1` supplies the required user-owned disc path, game directory and memory-card path. The executable and generated game code are local derived artifacts and are not redistributable by this project.

