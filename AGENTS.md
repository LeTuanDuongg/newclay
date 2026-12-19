# AGENTS.md — Independent Clay-Derived Language

## Goal
This repo is an independent language project forked from `jckarter/clay` (see `ROADMAP.md` for long-term architecture).

## Current Phase: Baseline on CI
- Work directly on `main` (single-trunk). No local LLVM/Docker — verify exclusively via GitHub Actions (`ubuntu-latest`).
- **Until tag `v0.1-baseline`:** Make minimal changes only to get the compiler building on modern CMake/C++17/LLVM and passing original tests.
- **After `v0.1-baseline`:** Freedom to break backward compatibility with Clay 2013 to implement CMIR, boundary type contracts, second-class references, and explicit allocators.
