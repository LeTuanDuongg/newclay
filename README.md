# Clay

> Clay v0.1 is the LLVM-based release. Development of the independent Clya language is planned at [LeTuanDuongg/clya](https://github.com/LeTuanDuongg/clya).

[![Build and tests](https://github.com/LeTuanDuongg/clay/actions/workflows/build.yml/badge.svg?branch=main)](https://github.com/LeTuanDuongg/clay/actions/workflows/build.yml)

Clay is an independent programming language for generic programming, derived
from [jckarter/clay](https://github.com/jckarter/clay). Its C++17 compiler
uses LLVM to generate native code.

## Project status

The [v0.1-baseline tag](https://github.com/LeTuanDuongg/clay/tree/v0.1-baseline)
preserves the working compiler and standard library on modern Linux.
The [baseline build](https://github.com/LeTuanDuongg/clay/actions/runs/50556472354)
passed all 424 original tests with Clang and LLVM 21.1.8 and CMake 4.5.1.

**Clay v2 is in planning.** The first milestone specifies CMIR, a typed
intermediate representation between Clay analysis and LLVM. Later milestones
cover boundary type contracts, second-class references and explicit allocators.
See the [Clay v2 roadmap](ROADMAP.md) for the sequence and completion criteria.

Development happens on `main`. Use the baseline tag for a fixed comparison point.

## Build and test

[GitHub Actions](https://github.com/LeTuanDuongg/clay/actions/workflows/build.yml)
runs on pushes to `main` and supports manual runs. The
[workflow](.github/workflows/build.yml) installs CMake, Ninja, Clang, LLVM
development files, libclang development files and Python 3 on `ubuntu-latest`.

The CI runner uses these commands from the repository root with Clang selected.

```sh
cmake -B build -G Ninja -DCMAKE_CXX_STANDARD=17
cmake --build build
cmake --build build --target test
```

The compiler is built at `build/compiler/clay`. Start with
[Hello World](examples/hello.clay) or browse the [examples](examples/).

## References

- [Language reference](doc/language-reference.md) and [primitives](doc/primitives-reference.md) describe the inherited language.
- [Development guidelines](AGENTS.md) cover the current project phase.
- [License](LICENSE.txt)
