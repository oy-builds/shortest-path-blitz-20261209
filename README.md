[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/oy-builds/shortest-path-blitz-20261209/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/oy-builds/shortest-path-blitz-20261209/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

# Shortest Path Blitz

A fast single-source shortest path solver for large sparse directed graphs
with non-negative integer edge weights (Python 3.13, standard library only).

## Approach

- Reads the single case from `/input/<id>.in` and writes answers to
  `/output/<id>.out` (stdin is closed in grading; nothing is printed).
- Parses the whole input with one C-speed `map(int, data.split())` pass and
  builds a flat CSR adjacency (prefix-sum offsets plus `to`/`w` arrays).
- Groups the queries by distinct source and runs Dijkstra (binary heap)
  once per source, stopping as soon as every target of that source is
  settled, so repeated query pairs cost nothing extra.
- Distances use a versioned (stamped) array instead of a fresh list per
  source, so many-source cases pay no O(N) reset.
- All arithmetic is exact Python `int` — path totals can exceed 2^53, so no
  floats are used anywhere. Zero-weight edges, parallel edges, self-loops,
  unreachable targets (`-1`) and `s == t` (`0`) are all handled.
