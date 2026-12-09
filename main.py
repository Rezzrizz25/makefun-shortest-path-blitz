"""Shortest Path Blitz: fastest exact solver.

Reads one case from $MAKEFUN_INPUT_DIR/<id>.in (/input by default, the only
file in that directory) and writes the answers to
$MAKEFUN_OUTPUT_DIR/<id>.out (/output by default). When the input directory
holds no case (local testing only), reads stdin and writes stdout instead.

One Dijkstra (binary heap, exact integers) per distinct query source, with
early exit once every target of that source is settled. Distances live in
reused arrays guarded by per-run visit marks, so a run costs O(reach), never
O(N) per source. Zero-weight edges, self-loops and parallel edges are all
handled by plain Dijkstra: non-negative weights only.
"""

import os
import sys
from heapq import heappop, heappush

INF = 10 ** 18


def solve(data):
    a = list(map(int, data.split()))
    n = a[0]
    m = a[1]
    q = a[2]

    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        u = a[idx]
        v = a[idx + 1]
        w = a[idx + 2]
        idx += 3
        adj[u].append((v, w))

    ans = [-1] * q
    if m == 0:
        # No edges: only s == t is reachable, at distance 0.
        for qi in range(q):
            if a[idx] == a[idx + 1]:
                ans[qi] = 0
            idx += 2
        return ans

    # Group queries by source; each query keeps its own output slot.
    by_src = {}
    by_get = by_src.get
    for qi in range(q):
        s = a[idx]
        t = a[idx + 1]
        idx += 2
        if s == t:
            ans[qi] = 0
        else:
            lst = by_get(s)
            if lst is None:
                by_src[s] = [(t, qi)]
            else:
                lst.append((t, qi))

    if not by_src:
        return ans

    dist = [INF] * n
    vis = [0] * n
    tmark = [0] * n
    mark = 0
    pop = heappop
    push = heappush

    for src, qlist in by_src.items():
        mark += 1
        # Distinct targets of this source.
        targets = {}
        for t, qi in qlist:
            lst = targets.get(t)
            if lst is None:
                targets[t] = [qi]
            else:
                lst.append(qi)
        need = len(targets)
        for t in targets:
            tmark[t] = mark

        dist[src] = 0
        vis[src] = mark
        heap = [(0, src)]
        found = 0
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            if tmark[u] == mark:
                found += 1
                if found == need:
                    break
            for v, w in adj[u]:
                nd = d + w
                if vis[v] != mark or nd < dist[v]:
                    vis[v] = mark
                    dist[v] = nd
                    push(heap, (nd, v))

        for t, qis in targets.items():
            d = dist[t] if vis[t] == mark else INF
            val = d if d != INF else -1
            for qi in qis:
                ans[qi] = val

    return ans


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    in_path = None
    out_path = None
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    for name in names:
        if name.endswith(".in"):
            in_path = os.path.join(in_dir, name)
            out_path = os.path.join(out_dir, name[:-3] + ".out")
            break

    if in_path is None:
        data = sys.stdin.buffer.read()
        out = "\n".join(map(str, solve(data))) + "\n"
        sys.stdout.write(out)
        return

    with open(in_path, "rb") as f:
        data = f.read()
    out = "\n".join(map(str, solve(data))) + "\n"
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w") as f:
        f.write(out)


if __name__ == "__main__":
    main()
