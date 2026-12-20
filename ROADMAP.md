# NewClay maintenance roadmap

The [v0.1-baseline tag](https://github.com/LeTuanDuongg/clay/tree/v0.1-baseline)
passed [424 original tests](https://github.com/LeTuanDuongg/clay/actions/runs/50556472354).
Current work maintains compatibility with modern toolchains and preserves
the original Clay language behavior, standard library and attribution.

- Fix reproducible compiler, runtime and toolchain regressions.
- Verify changes against the original test suite on GitHub Actions.
- Record supported compiler and LLVM versions from passing CI runs.

## Archived design proposals

The following milestones were drafted for an earlier language-development
direction. They are retained for reference and require explicit approval
before implementation. Clya development proceeds in its separate repository.

## M1 · Specify CMIR

The [CMIR specification draft](doc/cmir-spec.md) is ready for review.

CMIR (Clay Mid-level Intermediate Representation) will describe a typed
function specialization after overload resolution and before LLVM IR generation.

- [ ] Trace one integer function from [analyzeCallable](compiler/analyzer.hpp)
      through [InvokeEntry](compiler/invoketables.hpp) to [code generation](compiler/codegen.cpp).
      Identify which facts analysis supplies and which the backend reconstructs.
- [ ] Define blocks, typed values, addressable storage, operations, terminators
      and source locations. Explain where compile-time evaluation ends.
- [ ] Specify evaluation order, how branches merge values and how multiple
      results distinguish values from references. Keep Clay types visible through lowering.
- [ ] Write three examples showing Clay source, proposed CMIR and expected behavior.
      Cover integer arithmetic, a branch and a call returning a value and a reference.

**Done when** reviewers can follow each type and control-flow edge without
consulting LLVM. The design note includes invalid examples and their diagnostics.
Review the note before writing compiler code.

## M2 · Build and verify CMIR for one function

- [ ] Translate scalar parameters, constants, integer operations and a return
      for one resolved specialization alongside the current compiler.
- [ ] Add a deterministic text dump and verifier. Check undefined values,
      type mismatches, invalid branch targets and missing terminators.

**Done when** CI compares stable dumps and rejects invalid fixtures at the
correct source locations. The current backend still passes all 424 tests.

## M3 · Lower CMIR to LLVM

- [ ] Generate LLVM IR for the M2 subset. Add branches, loops, direct calls
      and multiple results incrementally. Carry element types into pointer operations.
- [ ] Compare stdout, stderr and exit status on both paths at O0 and O2.
      Run LLVM verification and report any fallback to direct code generation.

**Done when** both paths agree on every supported fixture and each CMIR-only
test fails explicitly if its input takes the old path.

## M4 · Make CMIR the default

- [ ] Cover aggregates, references, closures, cleanup, exceptions, external
      calls, intrinsics and embedded LLVM IR. Check ABI layout and debug locations.
- [ ] Exercise the JIT, REPL and binding generator separately. Switch the
      default after parity and retire the old path in a separate change.

**Done when** a clean Ubuntu build produces all tools and the default path
passes all 424 original tests without silent fallback.

## M5 · Boundary type contracts

- [ ] Decide which function, module and foreign-call boundaries require
      declared argument and result types, including generic specializations.
- [ ] Check contracts during analysis and verify them at CMIR calls and returns.
      Cover arity, type, result mode and ABI mismatches.

**Done when** invalid calls fail before LLVM emission. Diagnostics show the
declaration, call site and expected and actual types. Document migrations for
callers affected by intentional changes.

## M6 · Second-class references

- [ ] Define when references may be passed, returned, captured or stored.
      Specify lifetimes for locals, arguments, fields and temporaries.
- [ ] Track origins through branches, calls and multiple results. Test valid
      borrows, returning a reference to a local and capturing a temporary.

**Done when** invalid escapes are rejected at the source expression and
valid programs retain the same results at O0 and O2.

## M7 · Explicit allocators

- [ ] Specify allocation, alignment, failure, ownership transfer and release.
      Define how callers supply an allocator across module and foreign boundaries.
- [ ] Pilot one growable container. Test growth, moves, early returns,
      exceptions and partial construction with counting and failing allocators.

**Done when** the pilot uses the supplied allocator throughout and tests
detect leaks, double frees and frees through the wrong allocator.

## M8 · Clay v2 release candidate

- [ ] Publish a migration guide from the baseline, supported toolchains and known limitations.
- [ ] Run the full suite, diagnostic tests, ABI checks and representative examples on a clean CI runner.

**Done when** every original test is accounted for and no unexplained regression
remains. Each intentional incompatibility has a documented decision, migration
example and replacement coverage.

## Tracking progress

Work on `main` in small changes. Keep the baseline tag immutable.
Link the reviewed design for M1 and the passing [CI run](.github/workflows/build.yml)
for each implementation milestone before marking it complete.
