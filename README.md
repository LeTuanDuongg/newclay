# NewClay

[![Build and tests](https://github.com/LeTuanDuongg/newclay/actions/workflows/build.yml/badge.svg?branch=main)](https://github.com/LeTuanDuongg/newclay/actions/workflows/build.yml)

NewClay maintains the original [Clay programming language](https://github.com/jckarter/clay)
for modern C++17, LLVM, CMake and Python 3 toolchains. The compiler and
standard library retain their upstream history, attribution and BSD license.

The separate Clya project targets a new language and C11 bootstrap.
Bootstrap development is tracked in [LeTuanDuongg/clya-bootstrap](https://github.com/LeTuanDuongg/clya-bootstrap).

## Project status

The [v0.1-baseline tag](https://github.com/LeTuanDuongg/newclay/tree/v0.1-baseline)
preserves the working compiler and standard library on modern Linux.
The [baseline build](https://github.com/LeTuanDuongg/newclay/actions/runs/50556472354)
passed all 424 original tests with Clang and LLVM 21.1.8 and CMake 4.5.1.

Development happens on `main`. Use the baseline tag for a fixed comparison point.

## Build and test

[GitHub Actions](https://github.com/LeTuanDuongg/newclay/actions/workflows/build.yml)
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
- [License](LICENSE.txt)
