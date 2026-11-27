# Decisions

## ADR-001: use ps2-native-recomp as the initial base

Status: accepted, 2026-11-26.

`ps2-native-recomp` has the closest end-to-end match to this task: disc ingestion, static EE translation, native Windows link, runtime hardware compatibility and discovery of code missed by the first pass. Its MIT license is simpler for reuse than GPL-3.0, though locally derived commercial game output still cannot be distributed by this project.

`PS2Recomp` was not rejected as technically invalid; it was deferred because its documented stripped-retail path adds a Ghidra mapping step and its runtime currently calls out manual IOP/RPC work.

## ADR-002: preserve upstream runtime boundaries

Project code orchestrates and documents upstream rather than duplicating memory, graphics, audio or IOP components. Demonstrated incompatibilities should receive focused runtime fixes and regression tests.

## ADR-003: treat the edition name as unverified

The ISO proves its boot serial and contents but not the provenance or canonical name of the modification. Reports use verified serial/hash facts and keep the user label separate.

