[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/agetity/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/agetity/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# MST Blitz Solver

Fast, exact minimum spanning tree solver in pure Python 3.13 (standard library only), built for the make.fun bounty **"Minimum Spanning Tree Blitz: Fastest Solver Wins"**.

## Task

Read one undirected weighted graph from `/input/<id>.in` and write the total weight of its minimum spanning tree — or `-1` when the graph is not connected — to `/output/<id>.out`.

Input format: the first line holds `n` (vertices) and `m` (edges); each of the next `m` lines holds `u v w`, an undirected edge between vertices `u` and `v` (numbered `0` to `n-1`) of weight `w`, where `0 <= w < 2^62`. Loops and repeated edges may occur. `n` is at least 1; a graph of one vertex is connected and its answer is `0`.

## Algorithm

**Kruskal's algorithm**, optimised for CPU time (the contest is scored on CPU time, net of a do-nothing entry):

- Input is parsed with `bytes.split()` + `map(int, ...)` — both C loops.
- Edges are built with `zip()` over strided slices and sorted by the built-in C sort on `(weight, u, v)` tuples. When every weight is small (max `<= 4096`), a counting-sort bucket pass replaces the sort.
- Union-find is a single array: a negative entry marks a root and holds the negated tree size. Union by size keeps every tree `O(log n)` deep, so finds need no path compression and no per-edge function calls. The loop is fully inlined and stops as soon as `n - 1` edges are taken.
- Exact integer arithmetic throughout: weights go up to `2^62 - 1` and totals can pass `2^63`, so no floats are used anywhere.

## Verification

- `makefun grade-local --driver process` (Python 3.13.18, the grader's pinned runtime): **100 of 100 points, 7 of 7 public examples passed**, L1 regrade reproduced byte for byte.
- 741 randomised and targeted correctness cases match two independent references with **0 mismatches**.
- 9 large benchmarks modelled on the hidden tests all give the reference answer, each in 0.12–0.28 s wall time including interpreter start-up (hidden-test caps are 1.05–1.28 s).

## Files

- `main.py` — the solver (the entrypoint, run as `python3.13 main.py`).
- `LICENSE` — MIT.

## License

MIT. See `LICENSE`.
