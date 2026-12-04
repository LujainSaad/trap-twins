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
    w = [int(next(it)) for _ in range(n)]
    adj = [[] for _ in range(n)]
    for _ in range(n):
        u = int(next(it)) - 1
        v = int(next(it)) - 1
        adj[u].append(v)
        adj[v].append(u)

    visited = [0]*n
    parent = [-1]*n
    cycle_nodes = []
    found = False

    def dfs_cycle(u, p):
        nonlocal found
        if found:
            return
        visited[u] = 1
        for v in adj[u]:
            if v == p:
                continue
            if not visited[v]:
                parent[v] = u
                dfs_cycle(v, u)
                if found:
                    return
            else:
                # back-edge u -> v, record cycle
                # collect nodes from v to u along parent pointers
                cur = u
                cycle_nodes.append(v)
                while cur != v:
                    cycle_nodes.append(cur)
                    cur = parent[cur]
                found = True
                return

    dfs_cycle(0, -1)
    in_cycle = [False]*n
    for x in cycle_nodes:
        in_cycle[x] = True

    dp0 = [0]*n
    dp1 = [0]*n
    seen_tree = [False]*n

    def dfs_tree(u, p):
        seen_tree[u] = True
        dp1[u] = w[u]
        dp0[u] = 0
        for v in adj[u]:
            if v == p or in_cycle[v]:
                continue
            dfs_tree(v, u)
            dp1[u] += dp0[v]
            dp0[u] += max(dp0[v], dp1[v])

    # Compute dp for all non-cycle nodes by starting from neighbors of cycle nodes
    for c in cycle_nodes:
        for v in adj[c]:
            if in_cycle[v] or seen_tree[v]:
                continue
            dfs_tree(v, c)

    # Now compute dp for cycle nodes taking into account their attached trees
    for c in cycle_nodes:
        s1 = w[c]  # weight of c itself
        s0 = 0
        for v in adj[c]:
            if in_cycle[v]:
                continue
            # v is root of subtree attached to c
            # dp values already computed for that subtree root v
            s1 += dp0[v]
            s0 += max(dp0[v], dp1[v])
        dp1[c] = s1
        dp0[c] = s0

    m = len(cycle_nodes)
    # order cycle_nodes is already along cycle; ensure it's in proper order (it is)
    a0 = [dp0[x] for x in cycle_nodes]
    a1 = [dp1[x] for x in cycle_nodes]

    # Case 1: first node not selected
    # initialize for i=0
    INF_NEG = -10**30
    prev_not = a0[0]
    prev_sel = INF_NEG  # impossible because we force not selected at start
    for i in range(1, m):
        new_not = max(prev_not, prev_sel) + a0[i]
        new_sel = prev_not + a1[i]
        prev_not, prev_sel = new_not, new_sel
    ans1 = max(prev_not, prev_sel)  # last can be selected because first not selected

    # Case 2: first node selected -> last cannot be selected
    prev_not = INF_NEG
    prev_sel = a1[0]
    for i in range(1, m):
        new_not = max(prev_not, prev_sel) + a0[i]
        new_sel = prev_not + a1[i]
        prev_not, prev_sel = new_not, new_sel
    ans2 = prev_not  # last must be not selected because first selected

    ans = max(ans1, ans2)
    print(ans)

if __name__ == "__main__":
    main()
```