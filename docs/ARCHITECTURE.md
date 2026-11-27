# Architecture

The port uses upstream `ps2-native-recomp` rather than a new game engine. Its pipeline reads the disc's `SYSTEM.CNF`, extracts the boot ELF, translates discovered R5900/Emotion Engine blocks into C++, compiles those units for x86-64, and links them with a native PS2 compatibility runtime.

The runtime supplies the PS2 memory map, EE kernel behavior, interpreted IOP/IRX execution, SIF/RPC, DMA, GS/VIF/VU, SPU2, IPU, CD/DVD access, memory cards and SDL input/window/audio. Graphics are submitted through wgpu-native to Direct3D 12 or Vulkan. Dynamic code missed by the initial pass can be translated during exploration and retained for subsequent ahead-of-time builds.

Project scripts remain a thin orchestration layer. Compatibility fixes should normally go upstream or be maintained as small reproducible patches with tests; generated C++ is not a hand-maintained source tree.

