# Kruskal Blitz: Tuple-Sort Union-Find

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Gading123-alt/mst-kruskal-blitz/rank.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Gading123-alt/mst-kruskal-blitz/reward.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast exact minimum-spanning-tree solver for the MST Blitz bounty.

## How it wins time

- One C-speed tuple sort of `(weight, u, v)` edges — no key function,
  no per-edge Python comparisons beyond the sort itself.
- Edges are built in a single zip comprehension over the parsed ints,
  self-loops dropped on the way in.
- Union-find with path halving and union by size; the scan stops the
  instant the (n-1)-th tree edge lands, so the expensive tail of the
  sorted edge list is never walked.
- Exact Python integers: weights up to 2^62-1 sum without rounding.
- Disconnected graphs and the one-vertex graph answer -1 and 0
  through explicit early paths.

## Verification

- All 7 public kit examples match the reference (ex1..ex6 and
  p1-practice).
- 80/80 randomized differential tests against a reference Kruskal,
  including zero weights, self-loops and 2^62-1 weights.
- Practice case (1.54 MB input) runs in about 0.13 s wall including
  Python startup, twice byte-identical.

## Layout

- `main.py` — the whole solver, Python 3.13 standard library only.
  Reads the single graph in `/input`, writes `/output/<id>.out`.
- `LICENSE` — MIT.
