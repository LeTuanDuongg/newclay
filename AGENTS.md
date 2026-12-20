# AGENTS.md — Independent Clay-Derived Language

## Goal
This repo is an independent language project forked from `jckarter/clay` (see `ROADMAP.md` for long-term architecture).

## Current Phase: Clay v2 planning
- Work directly on `main` (single-trunk). No local LLVM/Docker — verify exclusively via GitHub Actions (`ubuntu-latest`).
- Keep `v0.1-baseline` immutable. Its 424 passing tests are the comparison point.
- Start with the M1 CMIR design in [ROADMAP.md](ROADMAP.md). Review it before implementation.
- Keep changes small and scoped to one milestone. Preserve baseline behavior during CMIR migration.
- Document intentional compatibility breaks, migration steps and tests for v2 language changes.
