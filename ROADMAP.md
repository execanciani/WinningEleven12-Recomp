# Roadmap

## Phase 0 — foundation (substantially complete)

- Pin and evaluate the recompilation runtime.
- Inventory the environment and disc.
- Add reproducible extraction, ELF inspection, documentation and tests.

## Phase 1 — first native execution (complete for boot sequence)

- Complete the portable LLVM/Ninja/runtime setup.
- Translate the verified boot ELF and link `WinningEleven12.exe`.
- Run headless and windowed; capture the first concrete failure with logs.
- Fix or report the first reusable runtime incompatibility with a regression test.

## Phase 2 — boot and presentation (initial path complete)

- Reach the first original rendered frame.
- Validate GS/VIF/VU behavior, video and audio timing.
- Discover dynamic EE and VU code through repeatable exploration runs.

## Phase 3 — menus and input (active)

- Reach the title/main menu.
- Verify keyboard and SDL controller mappings, hotplug and local multiplayer.
- Navigate team selection without game-logic substitutions.

## Phase 4 — a complete match

- Start, play and finish a match.
- Differentially validate simulation timing, AI, physics, animation and collisions.

## Phase 5 — completeness

- Audio, original save flow, modes, replays and long-session stability.
- Performance profiling and fixes for low/mid-range hardware.

## Phase 6 — optional PC improvements

- Resolution, true widescreen, configuration UI and mods only after fidelity is stable.

