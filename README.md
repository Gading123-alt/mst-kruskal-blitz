# Kruskal, but the sort is the tree

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Gading123-alt/mst-kruskal-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Gading123-alt/mst-kruskal-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A minimum-spanning-tree solver for up to 50,000 vertices and 100,000
edges with exact weights below 2^62. Columns are sliced apart at C
speed, bare indices are sorted by the weight column (no tuple
tie-breaks when weights repeat, no float anywhere), and union-find
with path halving and union by size walks the order once, stopping
the moment the tree closes. Disconnected graphs answer -1; totals
past 2^63 print in full.

Run: `python3 main.py` with `MAKEFUN_INPUT_DIR` holding one `.in`
file; the answer lands in `MAKEFUN_OUTPUT_DIR` as the matching `.out`.

Built for [make.fun](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).
