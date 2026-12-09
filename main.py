"""Shortest Path Blitz solver.

Reads one case from /input/<id>.in, writes answers to /output/<id>.out.
Groups queries by distinct source and runs Dijkstra once per source,
stopping as soon as every target of that source is settled.
Exact Python ints throughout (path totals can exceed 2**53).
"""
import os
import sys
from heapq import heappop, heappush


def find_case():
    """Return (input_path, output_path) for the single case in /input."""
    if len(sys.argv) > 1:
        cid = sys.argv[1]
        return "/input/%s.in" % cid, "/output/%s.out" % cid
    inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outp = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(n for n in os.listdir(inp) if n.endswith(".in"))
    cid = names[0][:-3]
    return os.path.join(inp, names[0]), os.path.join(outp, cid + ".out")


def main():
    in_path, out_path = find_case()
    with open(in_path, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n, m, q = nums[0], nums[1], nums[2]

    # Build CSR adjacency: start[u]..start[u+1] indexes edges out of u.
    # Slice the flat int stream into per-field lists (C-speed slicing),
    # then fill degrees and edges with zip iteration.
    en = 3 * m
    us = nums[3:3 + en:3]
    vs = nums[4:3 + en:3]
    ws = nums[5:3 + en:3]
    deg = [0] * n
    for u in us:
        deg[u] += 1
    start = [0] * (n + 1)
    for u in range(n):
        start[u + 1] = start[u] + deg[u]
    to = [0] * m
    w = [0] * m
    cur = start[:-1][:]  # write cursor per node
    for u, v, wt in zip(us, vs, ws):
        p = cur[u]
        to[p] = v
        w[p] = wt
        cur[u] = p + 1

    # Group queries by source; within a source, group by target.
    # queries[src] = {target: [answer positions]}
    queries = {}
    idx = 3 + 3 * m
    for qi in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        per_src = queries.get(s)
        if per_src is None:
            queries[s] = {t: [qi]}
        else:
            lst = per_src.get(t)
            if lst is None:
                per_src[t] = [qi]
            else:
                lst.append(qi)

    ans = [-1] * q
    dist = [0] * n
    seen = [0] * n
    stamp = 0

    if m == 0:
        # No edges: only s == t queries answer 0, the rest stay -1.
        for s, targets in queries.items():
            if s in targets:
                for qi in targets[s]:
                    ans[qi] = 0
        out = "\n".join(map(str, ans))
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w") as f:
            f.write(out)
            f.write("\n")
        return

    push = heappush
    pop = heappop
    for s, targets in queries.items():
        # s == t answers are 0 without any search.
        pending = set(targets)
        if s in pending:
            for qi in targets[s]:
                ans[qi] = 0
            pending.discard(s)
        if not pending:
            continue
        stamp += 1
        dist[s] = 0
        seen[s] = stamp
        heap = [(0, s)]
        while heap and pending:
            d, u = pop(heap)
            if d != dist[u] or seen[u] != stamp:
                continue
            if u in pending:
                for qi in targets[u]:
                    ans[qi] = d
                pending.discard(u)
                if not pending:
                    break
            base = start[u]
            for i in range(base, start[u + 1]):
                v = to[i]
                nd = d + w[i]
                if seen[v] != stamp or nd < dist[v]:
                    dist[v] = nd
                    seen[v] = stamp
                    push(heap, (nd, v))

    out = "\n".join(map(str, ans))
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as f:
        f.write(out)
        f.write("\n")


if __name__ == "__main__":
    main()
