```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    it = iter(data)
    try:
        n = next(it)
    except StopIteration:
        return
    w = [next(it) for _ in range(n)]
    adj = [[] for _ in range(n)]
    for _ in range(n):
        u = next(it) - 1
        v = next(it) - 1
        adj[u].append(v)
        adj[v].append(u)

    deg = [len(adj[i]) for i in range(n)]
    removed = [False]*n
    q = deque()
    for i in range(n):
        if deg[i] == 1:
            q.append(i)
    while q:
        u = q.popleft()
        if removed[u]:
            continue
        removed[u] = True
        for v in adj[u]:
            if not removed[v]:
                deg[v] -= 1
                if deg[v] == 1:
                    q.append(v)

    is_cycle = [not removed[i] for i in range(n)]
    cycle_nodes = [i for i in range(n) if is_cycle[i]]
    # compute dp for tree parts attached to cycle nodes
    dp0 = [0]*n
    dp1 = [0]*n
    visited = [False]*n  # for non-cycle nodes processed

    for c in cycle_nodes:
        tree0_sum = 0
        tree1_sum = 0
        for v in adj[c]:
            if is_cycle[v] or visited[v]:
                continue
            # iterative post-order DFS from v (parent is c)
            stack = [(v, c, 0)]
            while stack:
                node, parent, st = stack.pop()
                if st == 0:
                    stack.append((node, parent, 1))
                    for nb in adj[node]:
                        if nb == parent or is_cycle[nb]:
                            continue
                        stack.append((nb, node, 0))
                else:
                    s0 = 0
                    s1 = 0
                    for nb in adj[node]:
                        if nb == parent or is_cycle[nb]:
                            continue
                        s0 += max(dp0[nb], dp1[nb])
                        s1 += dp0[nb]
                    dp0[node] = s0
                    dp1[node] = w[node] + s1
                    visited[node] = True
            # after subtree root v computed
            tree0_sum += max(dp0[v], dp1[v])
            tree1_sum += dp0[v]
        dp0[c] = tree0_sum
        dp1[c] = w[c] + tree1_sum

    # order cycle nodes in cyclic order
    m = len(cycle_nodes)
    order = []
    if m > 0:
        start = cycle_nodes[0]
        cur = start
        prev = -1
        while True:
            order.append(cur)
            nxt = None
            for nb in adj[cur]:
                if is_cycle[nb] and nb != prev:
                    nxt = nb
                    break
            if nxt is None or nxt == start:
                break
            prev, cur = cur, nxt

    A = []
    B = []
    for c in order:
        A.append(dp0[c])
        B.append(dp1[c])

    A_total = sum(A)
    gains = [B[i] - A[i] for i in range(len(A))]
    g = [max(0, x) for x in gains]

    def robber(arr, l, r):
        if l > r:
            return 0
        prev = 0
        curr = arr[l]
        for i in range(l+1, r+1):
            prev, curr = curr, max(curr, prev + arr[i])
        return curr

    if len(g) == 0:
        best_gain = 0
    else:
        # choose max of two linear cases to avoid selecting both first and last
        if len(g) == 1:
            best_gain = g[0]
        else:
            best_gain = max(robber(g, 0, len(g)-2), robber(g, 1, len(g)-1))

    ans = A_total + best_gain
    print(ans)

if __name__ == "__main__":
    main()
```