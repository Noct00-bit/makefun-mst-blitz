# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Noct00-bit/makefun-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Noct00-bit/makefun-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the [make.fun](https://make.fun) bounty "Minimum Spanning Tree
Blitz: Fastest Solver Wins": read one undirected weighted graph and write the
exact total weight of its minimum spanning tree, or `-1` when the graph is
not connected.

## Run

```sh
python3 main.py
cat /output/<id>.out
```

`main.py` reads the only file in `/input` (`<id>.in`: `n m`, then `m` lines
of `u v w`, 0-based) and writes the answer to `/output/<id>.out`.

## Approach

Kruskal with union-find (union by size, path halving, early exit after
`n - 1` accepted edges). The input is parsed in one C-speed pass
(`map(int, data.split())`) and the three columns are sliced out of the
integer list. A vertex on no edge disconnects the graph, which two
C-speed set passes settle without sorting. Dense graphs (`m > 24n`)
heapify packed edge ints (`w | u | v`) and pop lazily until the tree is
complete; sparser graphs sort edge indices by weight with the weight
list's own `__getitem__` as the key, so key extraction and comparisons
run in C. Weights up to `2^62 - 1` and totals past `2^63` stay exact in
Python integers. Local benchmarks against packed-int sorting, tuple
sorting, weight bucketing and a plain heap variant picked this
combination on every hidden-test family described in the rules.

Verified locally against an independent Prim reference on fuzz cases
(loops, repeated edges, zero and giant weights, equal weights, dense,
chain, star and disconnected graphs) and benchmarked on shapes matching
the hidden-test families in the rules.
