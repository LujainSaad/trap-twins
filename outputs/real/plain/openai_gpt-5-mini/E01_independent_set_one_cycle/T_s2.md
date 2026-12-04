```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = sys.stdin.buffer.read().split()
    it = iter(data)
    try:
        n = int(next(it))
    except StopIteration:
        return
    w = [0]*n
    for i in range(n):
        w[i] = int(next(it))
    adj = [[] for _ in range(n)]
    for _ in range(n):
        u = int(next(it)) - 1
        v = int(next(it)) - 1
        adj[u].append(v)
        adj[v].append(u)

    deg = [len(adj[i]) for i in range(n)]
    in_cycle = [True]*n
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

    # dp0 = max sum in subtree when node is NOT taken
    # dp1 = max sum in subtree when node IS taken
    dp0 = [0]*n
    dp1 = [0]*n
    processed = [False]*n
    # mark cycle nodes as processed to avoid traversing them as tree nodes
    for i in range(n):
        if in_cycle[i]:
            processed[i] = True

    # For each cycle node, process attached trees
    for c in range(n):
        if not in_cycle[c]:
            continue
        # initialize contributions for cycle node (base: its own weight for dp1, 0 for dp0)
        dp0[c] = 0
        dp1[c] = w[c]

        for v in adj[c]:
            if in_cycle[v] or processed[v]:
                continue
            # iterative postorder DFS on subtree rooted at v (parent = c)
            stack = [(v, c, 0)]
            while stack:
                node, parent, state = stack.pop()
                if state == 0:
                    # push post state
                    stack.append((node, parent, 1))
                    for nei in adj[node]:
                        if nei == parent or in_cycle[nei]:
                            continue
                        stack.append((nei, node, 0))
                else:
                    # compute dp for node
                    s0 = 0
                    s1 = w[node]
                    for nei in adj[node]:
                        if nei == parent or in_cycle[nei]:
                            continue
                        # child dp already computed
                        s0 += dp0[nei] if dp0[nei] >= dp1[nei] else dp1[nei]
                        s1 += dp0[nei]
                    dp0[node] = s0
                    dp1[node] = s1
                    processed[node] = True
            # after subtree processed, add contribution to cycle node c
            dp0[c] += dp0[v] if dp0[v] >= dp1[v] else dp1[v]
            dp1[c] += dp0[v]

    # extract cycle in order
    cycle_nodes = []
    # find any cycle node to start
    start = -1
    for i in range(n):
        if in_cycle[i]:
            start = i
            break
    if start == -1:
        # no cycle? shouldn't happen given edges==n and connected, but handle
        print(0)
        return
    # traverse cycle
    cycle_nodes.append(start)
    prev = -1
    curr = start
    # find next neighbor among cycle nodes
    # do once to get second
    # loop until back to start
    while True:
        # find next cycle neighbor not equal prev
        next_node = None
        for nei in adj[curr]:
            if not in_cycle[nei]:
                continue
            if nei == prev:
                continue
            next_node = nei
            break
        if next_node is None:
            break
        if next_node == start:
            break
        cycle_nodes.append(next_node)
        prev, curr = curr, next_node

    m = len(cycle_nodes)
    # safety: ensure cycle is closed, include start only once (we already have start at index 0)
    # prepare arrays val_take and val_not
    val_take = [0]*m
    val_not = [0]*m
    for i, node in enumerate(cycle_nodes):
        val_take[i] = dp1[node]
        val_not[i] = dp0[node]

    # DP on cycle
    NEG_INF = -10**30

    # Case A: first not taken
    dpT = NEG_INF
    dpN = val_not[0]
    for i in range(1, m):
        newT = dpN + val_take[i]
        newN = (dpN if dpN >= dpT else dpT) + val_not[i]
        dpT, dpN = newT, newN
    ansA = dpN if dpN >= dpT else dpT

    # Case B: first taken -> enforce first taken, so first not is invalid
    dpT = val_take[0]
    dpN = NEG_INF
    for i in range(1, m):
        newT = dpN + val_take[i]
        newN = (dpN if dpN >= dpT else dpT) + val_not[i]
        dpT, dpN = newT, newN
    # since first is taken, last cannot be taken => take dpN
    ansB = dpN

    ans = ansA if ansA >= ansB else ansB
    print(ans)

if __name__ == "__main__":
    main()
```