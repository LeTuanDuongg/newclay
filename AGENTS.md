# Clay revive

Our continuation of jckarter/clay for modern Linux, C++17 and LLVM.

- Work directly on main. No feature branches. Ask before pushing or merging.
- Keep diffs minimal. Preserve language semantics, layout, style and original tests.
- Use GitHub Actions on ubuntu-latest for builds and tests. No local LLVM setup.
- Fix only the first failing group in the latest Actions log. Proceed in order.
  1. CMake configuration and LLVM discovery.
  2. C++17 headers, removed APIs and compiler diagnostics.
  3. LLVM API compatibility until clay links.
  4. Original test runner and codegen/runtime failures.
- Avoid speculative edits, refactors and new dependencies without approval.
- Review the diff and report changes, checks and push readiness in 2–4 bullets.
