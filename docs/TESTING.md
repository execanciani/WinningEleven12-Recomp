# Testing

`scripts/test.ps1` runs project unit tests. The current test suite validates rejection of malformed ELF input and correct parsing/bounds checking of a synthetic little-endian MIPS ELF32.

Upstream contains focused tests for EE/MMI, VU/VIF, GIF/GS, DMA, interrupts, IOP, SIF/RPC, CD/DVD, audio and memory cards. Relevant tests should be built and run whenever a runtime fix touches those subsystems.

Game milestones require observable evidence: expected frame/output, input sequence, log, exit status and, where feasible, comparison with console/PCSX2 behavior. “Did not crash” is not sufficient.

The current integration evidence is a deterministic 3,000-frame boot run with Start at frame 300 and Cross every 300 frames thereafter. Two consecutive rounds reached the frame limit without missing translated code. Captures at frames 2,100–3,000 show the main menu; the final log reports 14,749,552,977 EE cycles and 771,482 GS primitives. This establishes boot/menu rendering only, not gameplay compatibility.

