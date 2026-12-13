# mst-kruskal-blitz

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Gading123-alt/mst-kruskal-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Gading123-alt/mst-kruskal-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fastest minimum spanning tree solver in pure Python: the graph text is parsed
by the C JSON scanner, edges are ordered by sorting indices against the weight
column (no tuple construction, no tie comparisons on endpoints), and Kruskal
runs with union-by-size plus path halving, stopping the moment the tree is
complete. Exact integer arithmetic throughout, so weights near 2^62 and
answers past 2^63 stay exact.

## Run it

```sh
python3 main.py
```

Reads the single graph file in `/input` and writes the MST weight (or `-1`
when disconnected) to the matching file in `/output`.
