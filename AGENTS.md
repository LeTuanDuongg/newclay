# AGENTS.md — Clay Revival (Current Scope: Build & Test on CI)

## Goal
Minimally update `jckarter/clay` so it compiles and passes its original test suite on modern Linux (`ubuntu-latest`) with modern CMake, Clang, and LLVM.

## Hard Rules
- **Minimal diffs only:** Preserve original Clay semantics, syntax, and directory structure. Do NOT refactor into C++20 smart pointers or rewrite compiler passes unless required to compile or pass tests.
- **Single-trunk workflow:** Work directly on `main`. Do NOT create feature branches.
- **No local LLVM / Docker:** Build and verify exclusively via GitHub Actions (`.github/workflows/build.yml`).
- **One milestone at a time:**
  1. CMake/Config (`CMakeLists.txt` -> `cmake -B build -G Ninja` succeeds).
  2. C++17 & headers (fix missing `#include`s, removed APIs like `std::auto_ptr`).
  3. LLVM API compatibility in `compiler/` (until `clay` links cleanly).
  4. Test runner (Python 2 -> Python 3 if needed) and remaining test failures.
- **Roadmap reference:** Long-term "Clay 2.0" ideas live in `ROADMAP.md` — ignore them until Milestones 1–4 are green on CI.
