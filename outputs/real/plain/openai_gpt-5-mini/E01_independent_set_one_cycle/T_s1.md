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

    # Prepare accumulators for cycle nodes from their attached trees
    sum_dp0 = [0] * n   # sum of dp0 of children (non-cycle subtrees)
    sum_max = [0] * n   # sum of max(dp0,dp1) of children

    visited = [False] * n  # for non-cycle nodes processed

    # For each cycle node, process each attached subtree rooted at neighbor not in cycle
    for u in range(n):
        if not in_cycle[u]:
            continue
        for v in adj[u]:
            if in_cycle[v] or visited[v]:
                continue
            # iterative DFS postorder on subtree rooted at v with parent u
            stack = [(v, u, 0)]
            order = []
            parent = {}
            while stack:
                node, par, state = stack.pop()
                if state == 0:
                    parent[node] = par
                    stack.append((node, par, 1))
                    for nei in adj[node]:
                        if nei == par or in_cycle[nei]:
                            continue
                        stack.append((nei, node, 0))
                else:
                    order.append(node)
            # compute dp for nodes in order (postorder)
            dp0 = {}
            dp1 = {}
            for node in order:
                s0 = 0
                s1 = w[node]
                for nei in adj[node]:
                    if nei == parent[node] or in_cycle[nei]:
                        continue
                    # child processed
                    c0 = dp0[nei]
                    c1 = dp1[nei]
                    s0 += max(c0, c1)
                    s1 += c0
                dp0[node] = s0
                dp1[node] = s1
                visited[node] = True
            # root v contributes to u
            sum_dp0[u] += dp0[v]
            sum_max[u] += max(dp0[v], dp1[v])

    # Build cycle order list
    cyc_nodes = []
    start = -1
    for i in range(n):
        if in_cycle[i]:
            start = i
            break
    if start == -1:
        # no cycle? shouldn't happen given problem constraints
        print(0)
        return
    # traverse cycle
    cyc_nodes = []
    prev = -1
    u = start
    while True:
        cyc_nodes.append(u)
        # find next cycle neighbor not equal prev
        nxt = None
        for v in adj[u]:
            if in_cycle[v] and v != prev:
                nxt = v
                break
        if nxt is None:
            break
        prev, u = u, nxt
        if u == start:
            break

    m = len(cyc_nodes)
    yes = [0] * m
    notv = [0] * m
    for i, node in enumerate(cyc_nodes):
        yes[i] = w[node] + sum_dp0[node]
        notv[i] = sum_max[node]

    NEG = -10**30

    # Case A: first not chosen
    prev_not = notv[0]
    prev_yes = NEG
    for i in range(1, m):
        cur_yes = prev_not + yes[i]
        cur_not = max(prev_not, prev_yes) + notv[i]
        prev_yes, prev_not = cur_yes, cur_not
    ansA = max(prev_not, prev_yes)

    # Case B: first chosen -> last must not be chosen
    prev_not = NEG
    prev_yes = yes[0]
    for i in range(1, m):
        cur_yes = prev_not + yes[i]
        cur_not = max(prev_not, prev_yes) + notv[i]
        prev_yes, prev_not = cur_yes, cur_not
    ansB = prev_not  # last must be not chosen

    ans = max(ansA, ansB)
    print(ans)

if __name__ == "__main__":
    main()
```