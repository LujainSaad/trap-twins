```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = sys.stdin.read().strip().split()
    it = iter(data)
    try:
        n = int(next(it))
    except StopIteration:
        return
    w = [int(next(it)) for _ in range(n)]
    adj = [[] for _ in range(n)]
    for _ in range(n):
        u = int(next(it)) - 1
        v = int(next(it)) - 1
        adj[u].append(v)
        adj[v].append(u)

    deg = [len(adj[i]) for i in range(n)]
    q = deque()
    for i in range(n):
        if deg[i] == 1:
            q.append(i)

    in_cycle = [True] * n
    while q:
        u = q.popleft()
        if not in_cycle[u]:
            continue
        in_cycle[u] = False
        for v in adj[u]:
            deg[v] -= 1
            if deg[v] == 1:
                q.append(v)

    visited = [False] * n
    for i in range(n):
        if in_cycle[i]:
            visited[i] = True

    dp_in = [0] * n
    dp_out = [0] * n

    T_in = [0] * n
    T_out = [0] * n

    # For each cycle node, process attached trees
    for r in range(n):
        if not in_cycle[r]:
            continue
        in_contrib = 0
        out_contrib = 0
        for v in adj[r]:
            if visited[v]:
                continue
            # Iterative postorder DFS for subtree rooted at v (parent r)
            stack = [(v, r, 0)]
            while stack:
                node, parent, state = stack.pop()
                if state == 0:
                    visited[node] = True
                    stack.append((node, parent, 1))
                    for nei in adj[node]:
                        if nei != parent and not visited[nei]:
                            stack.append((nei, node, 0))
                else:
                    s_in = w[node]
                    s_out = 0
                    for nei in adj[node]:
                        if nei != parent:
                            s_in += dp_out[nei]
                            s_out += max(dp_in[nei], dp_out[nei])
                    dp_in[node] = s_in
                    dp_out[node] = s_out
            # accumulate contribution from this child subtree to root r
            in_contrib += dp_out[v]
            out_contrib += max(dp_in[v], dp_out[v])
        T_in[r] = w[r] + in_contrib
        T_out[r] = out_contrib

    # Build cycle order
    start = -1
    for i in range(n):
        if in_cycle[i]:
            start = i
            break
    cycle = []
    if start == -1:
        # No cycle? Shouldn't happen given problem statement, but fallback to tree case:
        # maximum independent set on tree: pick any root and dp
        # But per problem this won't occur.
        print(0)
        return
    prev = -1
    cur = start
    while True:
        cycle.append(cur)
        # find next cycle neighbor not equal prev
        nxt = -1
        for nei in adj[cur]:
            if in_cycle[nei] and nei != prev:
                nxt = nei
                break
        if nxt == start:
            break
        prev, cur = cur, nxt

    m = len(cycle)
    T_in_list = [T_in[x] for x in cycle]
    T_out_list = [T_out[x] for x in cycle]

    NEG = -10**30

    # Case 1: first excluded
    excl = T_out_list[0]
    incl = NEG
    for i in range(1, m):
        new_excl = max(excl, incl) + T_out_list[i]
        new_incl = excl + T_in_list[i]
        excl, incl = new_excl, new_incl
    ans1 = max(excl, incl)

    # Case 2: first included
    excl = NEG
    incl = T_in_list[0]
    for i in range(1, m):
        new_excl = max(excl, incl) + T_out_list[i]
        new_incl = excl + T_in_list[i]
        excl, incl = new_excl, new_incl
    ans2 = excl  # last must be excluded because first is included

    ans = max(ans1, ans2)
    print(ans)

if __name__ == "__main__":
    main()
```