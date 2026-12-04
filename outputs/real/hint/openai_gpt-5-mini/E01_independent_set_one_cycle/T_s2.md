```python
#!/usr/bin/env python3
import sys
sys.setrecursionlimit(1 << 25)

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    w = [0] * (n + 1)
    for i in range(1, n+1):
        w[i] = int(next(it))
    adj = [[] for _ in range(n+1)]
    for _ in range(n):
        u = int(next(it)); v = int(next(it))
        adj[u].append(v)
        adj[v].append(u)

    vis = [0] * (n+1)
    parent = [0] * (n+1)
    in_cycle = [False] * (n+1)
    cycle = []
    found = [False]

    def dfs_cycle(u, p):
        if found[0]:
            return True
        vis[u] = 1
        parent[u] = p
        for v in adj[u]:
            if v == p:
                continue
            if vis[v] == 0:
                if dfs_cycle(v, u):
                    return True
            elif vis[v] == 1:
                # found back edge u->v, reconstruct cycle from u to v via parents
                cur = u
                cycle_nodes = [cur]
                while cur != v:
                    cur = parent[cur]
                    cycle_nodes.append(cur)
                # cycle_nodes is [u, parent[u], ..., v], and edge (v,u) closes cycle
                for node in cycle_nodes:
                    in_cycle[node] = True
                cycle.extend(cycle_nodes)
                found[0] = True
                return True
        vis[u] = 2
        return False

    # start dfs from 1
    dfs_cycle(1, -1)

    # dp arrays
    dp0 = [0] * (n+1)
    dp1 = [0] * (n+1)
    seen = [False] * (n+1)

    def dfs_tree(u, p):
        seen[u] = True
        dp0u = 0
        dp1u = w[u]
        for v in adj[u]:
            if v == p or in_cycle[v]:
                continue
            dfs_tree(v, u)
            dp0u += max(dp0[v], dp1[v])
            dp1u += dp0[v]
        dp0[u] = dp0u
        dp1[u] = dp1u

    # run dfs_tree on all non-cycle nodes connected to cycle nodes
    # also ensure all non-cycle nodes get processed (in case some trees are nested)
    for c in cycle:
        for v in adj[c]:
            if not in_cycle[v] and not seen[v]:
                dfs_tree(v, c)

    # For completeness, there shouldn't be other components, but process any remaining non-cycle nodes
    for i in range(1, n+1):
        if not in_cycle[i] and not seen[i]:
            dfs_tree(i, -1)

    # compute weights for cycle DP
    cyc = cycle[:]  # list of nodes in cycle in order
    m = len(cyc)
    choose = [0] * m
    notchoose = [0] * m
    for idx, node in enumerate(cyc):
        sum_not = 0
        sum_max = 0
        for v in adj[node]:
            if in_cycle[v]:
                continue
            sum_not += dp0[v]
            sum_max += max(dp0[v], dp1[v])
        # if we choose the cycle node, we get its weight plus contributions when children are not chosen
        choose[idx] = w[node] + sum_not
        notchoose[idx] = sum_max

    if m == 0:
        # no cycle? should not happen per problem
        print(0)
        return

    # Case 1: first not chosen
    NEG = -10**30
    f0_not = [NEG, NEG]  # dummy
    # we'll run iterative DP
    # f_prev_not, f_prev_yes
    f_prev0 = notchoose[0]
    f_prev1 = NEG  # cannot choose first in this case
    for i in range(1, m):
        f0 = max(f_prev0, f_prev1) + notchoose[i]
        f1 = f_prev0 + choose[i]
        f_prev0, f_prev1 = f0, f1
    res1 = max(f_prev0, f_prev1)

    # Case 2: first chosen -> last must be not chosen
    f_prev0 = NEG
    f_prev1 = choose[0]
    for i in range(1, m):
        f0 = max(f_prev0, f_prev1) + notchoose[i]
        f1 = f_prev0 + choose[i]
        f_prev0, f_prev1 = f0, f1
    res2 = f_prev0  # last must be not chosen because first chosen

    ans = max(res1, res2)
    print(ans)

if __name__ == "__main__":
    main()
```