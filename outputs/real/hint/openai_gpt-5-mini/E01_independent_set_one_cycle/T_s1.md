```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    w = [int(next(it)) for _ in range(n)]
    adj = [[] for _ in range(n)]
    for _ in range(n):
        u = int(next(it)) - 1
        v = int(next(it)) - 1
        adj[u].append(v)
        adj[v].append(u)

    # Find cycle nodes by leaf removal
    deg = [len(adj[i]) for i in range(n)]
    in_cycle = [True] * n
    q = deque()
    for i in range(n):
        if deg[i] == 1:
            q.append(i)
    while q:
        u = q.popleft()
        if not in_cycle[u]:
            continue
        in_cycle[u] = False
        for v in adj[u]:
            deg[v] -= 1
            if deg[v] == 1:
                q.append(v)

    # dp arrays
    dp0 = [0] * n  # max sum in subtree when node excluded
    dp1 = [0] * n  # when node included
    visited = [False] * n

    # For non-cycle components (trees attached to cycle), compute dp by iterative postorder
    for c in range(n):
        if in_cycle[c]:
            dp1[c] = w[c]  # will add subtree contributions
            dp0[c] = 0

    for u in range(n):
        if in_cycle[u] or visited[u]:
            continue
        # u is in a tree part. We'll do iterative DFS starting from u.
        stack = [(u, -1, False)]
        visited[u] = True
        while stack:
            node, parent, seen = stack.pop()
            if not seen:
                stack.append((node, parent, True))
                for v in adj[node]:
                    if v == parent or in_cycle[v]:
                        continue
                    if not visited[v]:
                        visited[v] = True
                        stack.append((v, node, False))
            else:
                # compute dp for node
                incl = w[node]
                excl = 0
                for v in adj[node]:
                    if v == parent or in_cycle[v]:
                        continue
                    incl += dp0[v]
                    excl += max(dp0[v], dp1[v])
                dp0[node] = excl
                dp1[node] = incl
        # After finishing component, the root u might be connected to a cycle node as child.
        # Its contribution will be added when processing that cycle node below.

    # Now attach tree contributions to cycle nodes: for each cycle node, for neighbors not in_cycle,
    # incorporate their dp into cycle node dp.
    for c in range(n):
        if not in_cycle[c]:
            continue
        for v in adj[c]:
            if in_cycle[v]:
                continue
            # v is root of a tree attached to c
            dp0[c] += max(dp0[v], dp1[v])
            dp1[c] += dp0[v]

    # Build ordered cycle list
    cycle_nodes = []
    start = -1
    for i in range(n):
        if in_cycle[i]:
            start = i
            break
    if start == -1:
        # no cycle? by problem statement shouldn't happen (n edges, n nodes)
        print(sum(max(dp0[i], dp1[i]) for i in range(n)))
        return
    cycle_nodes.append(start)
    prev = -1
    cur = start
    while True:
        # find next in-cycle neighbor not equal prev
        nxt = None
        for v in adj[cur]:
            if not in_cycle[v]:
                continue
            if v == prev:
                continue
            nxt = v
            break
        if nxt is None:
            break
        if nxt == start:
            break
        cycle_nodes.append(nxt)
        prev, cur = cur, nxt
    m = len(cycle_nodes)

    # If only one in_cycle node? For unicyclic graph, cycle length >= 3 per constraints n>=3, but handle anyway.
    NEG = -10**30
    if m == 1:
        # single node cycle (self-loop impossible per problem), but handle:
        ans = max(dp0[cycle_nodes[0]], dp1[cycle_nodes[0]])
        print(ans)
        return

    # prepare arrays of dp0/dp1 for cycle in order
    arr0 = [dp0[v] for v in cycle_nodes]
    arr1 = [dp1[v] for v in cycle_nodes]

    # DP on cycle: case 1 include first
    # f0 = excluded, f1 = included
    # case include first -> first included, so f1[0]=arr1[0], f0[0]=NEG
    f0 = NEG
    f1 = arr1[0]
    for i in range(1, m):
        nf0 = max(f0, f1) + arr0[i]
        nf1 = f0 + arr1[i]
        f0, f1 = nf0, nf1
    ans1 = f0  # last must be excluded because first included

    # case exclude first -> f0[0]=arr0[0], f1[0]=NEG
    f0 = arr0[0]
    f1 = NEG
    for i in range(1, m):
        nf0 = max(f0, f1) + arr0[i]
        nf1 = f0 + arr1[i]
        f0, f1 = nf0, nf1
    ans2 = max(f0, f1)

    print(max(ans1, ans2))

if __name__ == "__main__":
    main()
```