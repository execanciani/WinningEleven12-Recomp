# Known issues

- The native executable reaches the main menu under automated exploration, but team selection and complete matches have not been tested.
- Keyboard/controller behavior has not been interactively verified for this game.
- Audio drivers and RPC services initialize, but audible output and A/V synchronization have not been verified.
- The memory card is detected as new/unformatted; save/load and corruption resistance have not been tested.
- Headless exploration recorded no VU0/VU1 programs, so those paths still use runtime interpretation/dynamic compilation until windowed gameplay records them.
- The workspace path is long and may trigger legacy Windows path limits in deep generated paths.
- Native menu rendering verifies the “Winning Eleven 12 Plus — Season 2008 / By 3G” label and Thai UI. Static evidence still identifies an `SLPM_663.74` WE10/PES6-family executable; the mod's full provenance is unknown.
- AFS internals, overlays and dynamically loaded executable regions remain unanalyzed.

