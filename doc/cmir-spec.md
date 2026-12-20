# Archived CMIR design proposal

Archived M1 review draft linked from the [NewClay roadmap](../ROADMAP.md).
This proposal requires explicit scope approval before implementation.
The examples specify intended behavior. Their CMIR dumps are illustrative.

## Where CMIR fits

CMIR represents one typed runtime specialization after overload resolution.
The proposed boundary is an analyzed invocation and its body on input, and
a verified CMIR function on output. LLVM emission consumes that function.
The baseline remains the reference for observable behavior through M4.

### Trace an integer call today

1. For `add32(a: Int32, b: Int32) = a + b;`, a call with two `Int32`
   arguments reaches `analyzeCallable`. It uses `lookupInvokeEntry` to
   select an overload and reuse the corresponding invocation. Forwarded
   argument categories matter alongside types. See [analyzer.cpp](../compiler/analyzer.cpp#L2150).
2. `analyzeCodeBody` binds fixed and variadic parameters into the body's
   environment. For inferred results it analyzes statements and records
   result types and reference flags. When return specs are explicit or
   the body is embedded LLVM, it evaluates those specs and can mark the
   entry analyzed without walking a Clay statement body. See
   [analyzer.cpp](../compiler/analyzer.cpp#L2323) and [InvokeEntry](../compiler/invoketables.hpp#L19).
3. `codegenCallCode` either inlines the selected body or generates it on
   demand. The current internal ABI passes argument addresses and
   caller-owned result slots, with an extra level of indirection for
   reference results. The LLVM function's own return carries exception status.
   See [codegen.cpp](../compiler/codegen.cpp#L2501) and [function emission](../compiler/codegen.cpp#L2883).
4. While walking the AST, code generation queries analysis again for
   subexpressions and builds LLVM blocks, temporaries and stores. The
   ordinary same-type numeric addition overload delegates to `numericAdd`.
   A CMIR builder may reuse those analysis queries to identify the actual
   callee or primitive and operand modes. The LLVM emitter will receive these
   decisions explicitly. See [numeric overloads](../lib-clay/core/numbers/numbers.clay#L278)
   and [statement emission](../compiler/codegen.cpp#L3693).

### Responsibilities at the boundary

| Analysis and compile-time evaluation | CMIR builder | LLVM emitter |
|---|---|---|
| Select overloads and specializations, evaluate statics and expand compile-time constructs | Resolve each supported body operation using existing analysis, make loads, storage, effects and edges explicit, and preserve origin locations | Choose ABI locations, create LLVM types and blocks, and lower exception status, result slots and debug metadata |

Static-only arguments contribute to specialization identity. They do not
become runtime operands once consumed by analysis. Runtime constants produced
by evaluation enter CMIR as typed constants. Call-by-name bodies, unresolved
recursive analysis, embedded LLVM and other unsupported constructs need an
explicit unsupported result until their milestone covers them. An analyzed
signature alone does not establish that its body can be translated.

## Representation

- **Functions.** Identity includes the selected callable, specialization and
  forwarding distinctions. A signature lists ordered runtime parameters and
  ordered results, with value or reference mode for every result. A reference
  parameter binds to caller storage. Value expressions used as arguments may
  require a temporary under the baseline calling rules.
- **Values and storage.** A value is a typed SSA result. A place denotes
  addressable storage with a Clay element type, such as an argument binding
  or a local slot. Store and load are explicit. Two places may alias.
  A reference result denotes a place and preserves its identity when passed
  to another operation. It must not implicitly copy the contents.
- **Blocks.** The entry receives runtime parameters. Other blocks may declare
  arguments. Each incoming edge supplies the exact types and modes in order.
  Block arguments represent merges and can carry loop state. Every block ends
  with a terminator such as `br`, `condbr` or `ret`. The first executable
  subset needs only `ret`.
- **Operations.** M2 needs constants, scalar argument reads and integer
  arithmetic. M3 adds control flow and resolved direct calls. Operations
  carry Clay types until LLVM lowering. Annotate effectful operations and
  preserve their execution order. A plain `call` in the examples is proven
  non-throwing. Bodies with exceptional or cleanup edges remain outside
  that subset until those edges can be represented explicitly.
- **Locations and dumps.** Keep the source span of each operation and
  terminator, with a specialization or call-site origin where needed.
  Give synthetic instructions their originating expression or statement.
  Number blocks and values in deterministic traversal order, with no
  pointer addresses or hash-table order in dumps.

Use block arguments rather than reconstructing merges from AST nodes in the
LLVM emitter. This gives the verifier one place to check edge arity, types
and modes, including loop back edges.

## Evaluation and aliasing

Evaluate operands in the order prescribed by the existing lowering for the
construct. The examples evaluate explicit call arguments left to right and
evaluate only the selected branch. Preserve short-circuit operators as
control flow when they are covered. Reads, writes and calls retain their
relative order wherever a change could affect observable behavior.
Do not infer disjoint storage from argument identity or from equal types.
Returning a value captures its contents at the return expression. Returning
a reference preserves storage identity. M1 records result modes without
introducing new lifetime restrictions. M6 specifies and enforces escape rules.

## Worked examples

The dumps show runtime semantics before ABI lowering. Types are Clay types.
`place<T>` is an internal operand mode, and `ref T` is a result mode.

### Integer arithmetic

```clay
add32(a: Int32, b: Int32) = a + b;
```

```text
func @add32(%a: place<Int32>, %b: place<Int32>) -> Int32
entry:
  %left: Int32 = load %a
  %right: Int32 = load %b
  %sum: Int32 = add %left, %right
  ret %sum
```

Calling with 20 and 22 returns 42. The primitive implements the baseline
integer addition for those operands. The dump supplies no stronger
overflow guarantees to LLVM than the selected Clay primitive.

### Conditional value

```clay
choose(c: Bool, a: Int32, b: Int32) {
    if (c) return a;
    else return b;
}
```

```text
func @choose(%c: place<Bool>, %a: place<Int32>, %b: place<Int32>) -> Int32
entry:
  %cond: Bool = load %c
  condbr %cond, yes, no
yes:
  %left: Int32 = load %a
  br join(%left)
no:
  %right: Int32 = load %b
  br join(%right)
join(%result: Int32):
  ret %result
```

With arguments true, 10 and 20 the result is 10. With false it is 20.
The dump merges the two source returns into one exit block. The branch
selects which place the body reads. Argument expressions at
the call site still follow Clay's argument evaluation rules.

### Call with a value and a reference result

```clay
snapshot(ref x: Int32) = forward x + Int32(0), x;
through(ref x: Int32) = forward ..snapshot(x);
```

```text
func @snapshot(%x: place<Int32>) -> (Int32, ref Int32)
entry:
  %old: Int32 = load %x
  %zero: Int32 = const 0
  %copy: Int32 = add %old, %zero
  ret %copy, ref %x

func @through(%x: place<Int32>) -> (Int32, ref Int32)
entry:
  %copy: Int32, %alias: place<Int32> = call @snapshot(%x)
  ret %copy, ref %alias
```

If the caller's variable contains 7, the first result stays 7 after
writing 9 through the second. The caller's variable becomes 9.
The baseline already exercises mixed forward result modes in
[the return type tests](../test/lang/returntypes/analyzer/main.clay).

## Invalid examples and expected diagnostics

| Invalid CMIR | Diagnostic anchored to the originating source |
|---|---|
| `add %missing, %right` | Undefined value `%missing` at the addition |
| A use reached along a branch where its value was never defined | Definition does not dominate use at the consuming expression |
| `br join(%cond)` when `join` expects `Int32` | Branch argument 1 expects `Int32`, received `Bool` at the branch |
| `br absent()` | Unknown block target at the branch |
| Block `yes` ends after its `load` | Missing terminator at the end of the originating branch |
| `ret %copy, %copy` for `(Int32, ref Int32)` | Result 2 expects a reference to `Int32`, received an `Int32` value at the return |

M2 tests the invariants it can represent. M3 adds the edge and mixed-mode
checks with their corresponding operations. An unsupported source construct
is reported separately from malformed CMIR.

## Review decisions

Confirm the analyzed-invocation boundary, block arguments, explicit
places and ordered result modes. Confirm the three examples and diagnostics
before implementing M2. Capture any deliberate divergence from baseline
behavior in the later milestone that owns it.
