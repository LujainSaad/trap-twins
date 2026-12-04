```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = sys.stdin.buffer.read().split()
    it = iter(data)
    n = int(next(it))
    w = [int(next(it)) for _ in range(n)]
    adj = [[] for _ in range(n)]
    for _ in range(n):
        u = int(next(it)) - 1
        v = int(next(it)) - 1
        adj[u].append(v)
        adj[v].append(u)

    # Find cycle nodes by pruning leaves
    deg = [len(adj[i]) for i in range(n)]
    in_cycle = [True] * n
    q = deque()
    for i in range(n):
        if deg[i] == 1:
            q.append(i)
    while q:
        u = q.popleft()
        in_cycle[u] = False
        for v in adj[u]:
            deg[v] -= 1
            if deg[v] == 1:
                q.append(v)

    # DP arrays for tree nodes
    dp0 = [0] * n
    dp1 = [0] * n
    visited = [False] * n

    sys.setrecursionlimit(1 << 25)
    # Use recursion for tree DP
    def dfs(u, p):
        visited[u] = True
        dp1[u] = w[u]
        dp0[u] = 0
        for v in adj[u]:
            if v == p or in_cycle[v]:
                continue
            dfs(v, u)
            dp1[u] += dp0[v]
            dp0[u] += max(dp0[v], dp1[v])

    # For each cycle node, process its attached trees
    # But first run dfs from each non-cycle neighbor to fill dp arrays
    for u in range(n):
        if in_cycle[u]:
            for v in adj[u]:
                if not in_cycle[v] and not visited[v]:
                    dfs(v, u)

    # Build ordered cycle list
    cycle_nodes = []
    # find any cycle node
    start = -1
    for i in range(n):
        if in_cycle[i]:
            start = i
            break
    if start == -1:
        # No cycle? (shouldn't happen given edges==n and connected) fallback: treat as tree maximum independent set
        # Do a tree DP rooted at 0
        visited = [False]*n
        sys.setrecursionlimit(1 << 25)
        def dfs_all(u, p):
            visited[u] = True
            dp1[u] = w[u]
            dp0[u] = 0
            for v in adj[u]:
                if v == p:
                    continue
                dfs_all(v, u)
                dp1[u] += dp0[v]
                dp0[u] += max(dp0[v], dp1[v])
        dfs_all(0, -1)
        print(max(dp0[0], dp1[0]))
        return

    # traverse cycle in order
    cycle_nodes.append(start)
    prev = -1
    curr = start
    while True:
        # find next neighbor in cycle that's not prev
        nxt = -1
        for v in adj[curr]:
            if in_cycle[v] and v != prev:
                nxt = v
                break
        if nxt == -1:
            break
        if nxt == start:
            break
        cycle_nodes.append(nxt)
        prev, curr = curr, nxt
    m = len(cycle_nodes)
    # compute f0,f1 for cycle nodes
    f0 = [0]*m
    f1 = [0]*m
    for idx, u in enumerate(cycle_nodes):
        s0 = 0
        s1 = w[u]
        for v in adj[u]:
            if in_cycle[v]:
                continue
            s1 += dp0[v]
            s0 += max(dp0[v], dp1[v])
        f0[idx] = s0
        f1[idx] = s1

    # DP on cycle: two cases
    NEG_INF = -10**30

    # case 1: first not chosen
    dp_prev0 = f0[0]
    dp_prev1 = NEG_INF
    for i in range(1, m):
        dp1_i = f1[i] + dp_prev0
        dp0_i = f0[i] + max(dp_prev0, dp_prev1)
        dp_prev0, dp_prev1 = dp0_i, dp1_i
    res1 = max(dp_prev0, dp_prev1)

    # case 2: first chosen
    dp_prev0 = NEG_INF
    dp_prev1 = f1[0]
    for i in range(1, m):
        dp1_i = f1[i] + dp_prev0
        dp0_i = f0[i] + max(dp_prev0, dp_prev1)
        dp_prev0, dp_prev1 = dp0_i, dp1_i
    # last cannot be chosen because first chosen -> ensure last not chosen:
    res2 = dp_prev0

    result = max(res1, res2)
    print(result)

if __name__ == "__main__":
    main()
```