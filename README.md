# Shortest Path Blitz: Fastest Solver Wins

[![make.fun bounty](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![make.fun rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Rezzrizz25/makefun-shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![make.fun reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Rezzrizz25/makefun-shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A Python 3.13 program that answers single-source shortest path queries on
large sparse directed graphs with non-negative integer edge weights — fast
and exactly. Built for the [make.fun "Shortest Path Blitz: Fastest Solver
Wins" bounty](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6).

Join make.fun with my referral link: https://make.fun/r/v4m1pbv2

## How it works

For each test case the program reads `/input/<id>.in` (one line `N M Q`,
then `M` lines `u v w` for a directed edge, then `Q` lines `s t` per query)
and writes one answer per query to `/output/<id>.out`: the exact minimum
total weight from `s` to `t`, or `-1` when `t` is unreachable.

- One Dijkstra (binary heap, exact integers — no floats, so answers past
  2^53 stay exact) per distinct query source, never one per query.
- Early exit: the search stops as soon as every target of that source is
  settled, so it never explores past the last target asked.
- Distances live in reused arrays guarded by per-run visit marks, so a run
  costs O(reach), never O(N) per source — cheap even with hundreds of
  different sources.
- Zero-weight edges, self-loops, parallel edges and `s == t` (answer `0`)
  are all handled; a graph with no edges answers without searching.

## Run it

```sh
python3.13 main.py
```

Standard library only, no network, deterministic output (two runs write
identical bytes).

## License

MIT — see [LICENSE](LICENSE).
