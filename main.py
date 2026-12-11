"""Minimum Spanning Tree solver for the make.fun MST Blitz bounty.

Reads one undirected weighted graph from /input/<id>.in (the only file in
/input) and writes the total weight of a minimum spanning tree, or -1 when
the graph is not connected, to /output/<id>.out.

Algorithm: Kruskal's algorithm. Exact integer arithmetic throughout:
weights go up to 2**62 - 1 and totals can pass 2**63, so no floats anywhere.

Speed notes (the contest is scored on CPU time, net of a do-nothing entry):
  * Input is parsed with bytes.split() + map(int, ...) -- both C loops.
  * Edges are built with zip() over strided slices, then sorted by the
    built-in C sort on (weight, u, v) tuples. When every weight is small
    (max <= 4096) a counting-sort bucket pass replaces the sort.
  * Union-find is a single array: a negative entry marks a root and holds
    the negated tree size; union by size keeps every tree O(log n) deep,
    so finds need no path compression and no per-edge function calls.
    The loop is fully inlined and stops as soon as n - 1 edges are taken.
  * Loops (u == v) are rejected by the find comparison itself, and
    repeated edges are handled naturally by the sort order.
"""

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"

# Above this maximum weight the counting-sort fast path is not used.
_SMALL_WEIGHT_MAX = 4096


def _kruskal_counting(n, need, ws, us, vs, maxw):
    """Kruskal with edges bucketed by weight (all weights <= maxw)."""
    buckets = [[] for _ in range(maxw + 1)]
    for w, u, v in zip(ws, us, vs):
        buckets[w].append((u, v))
    par = [-1] * n
    total = 0
    taken = 0
    for w in range(maxw + 1):
        for u, v in buckets[w]:
            ru = u
            while par[ru] >= 0:
                ru = par[ru]
            rv = v
            while par[rv] >= 0:
                rv = par[rv]
            if ru != rv:
                if par[ru] > par[rv]:
                    ru, rv = rv, ru
                par[ru] += par[rv]
                par[rv] = ru
                total += w
                taken += 1
                if taken == need:
                    return total
    return total if taken == need else -1


def _kruskal_sorted(n, need, edges):
    """Kruskal over edges already sorted by (weight, u, v)."""
    par = [-1] * n
    total = 0
    taken = 0
    for w, u, v in edges:
        ru = u
        while par[ru] >= 0:
            ru = par[ru]
        rv = v
        while par[rv] >= 0:
            rv = par[rv]
        if ru != rv:
            if par[ru] > par[rv]:
                ru, rv = rv, ru
            par[ru] += par[rv]
            par[rv] = ru
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def solve(data):
    """Return the MST total weight of the graph in `data` (bytes), or -1."""
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        return 0
    if m == 0:
        return -1

    # nums layout: n, m, u0, v0, w0, u1, v1, w1, ...
    ws = nums[4::3]
    maxw = max(ws)
    need = n - 1
    if maxw <= _SMALL_WEIGHT_MAX:
        return _kruskal_counting(n, need, ws, nums[2::3], nums[3::3], maxw)
    edges = list(zip(ws, nums[2::3], nums[3::3]))
    edges.sort()
    return _kruskal_sorted(n, need, edges)


def _find_case(in_dir):
    names = [nm for nm in os.listdir(in_dir) if nm.endswith(".in")]
    return names[0] if names else None


def main():
    # The harness exposes the mounts through environment variables on every
    # driver (MAKEFUN_INPUT_DIR is /input in the container, a host staging
    # directory under `grade-local --driver process`); fall back to the
    # literal container paths.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or INPUT_DIR
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or OUTPUT_DIR
    name = _find_case(in_dir) if os.path.isdir(in_dir) else None
    if name is None:
        raise FileNotFoundError("no .in file found in %s" % in_dir)
    case_id = name[:-3]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    answer = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, case_id + ".out"), "w") as f:
        f.write(str(answer))
        f.write("\n")


if __name__ == "__main__":
    main()
