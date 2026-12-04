```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    m = next(it)
    adj = [[] for _ in range(n)]
    adj_rev = [[] for _ in range(n)]
    for _ in range(m):
        u = next(it) - 1
        v = next(it) - 1
        adj[u].append(v)
        adj_rev[v].append(u)

    visited = [False] * n
    order = []
    stack = []
    for s in range(n):
        if visited[s]:
            continue
        # iterative DFS to produce finishing order
        stack.append((s, 0))
        visited[s] = True
        while stack:
            v, idx = stack[-1]
            if idx < len(adj[v]):
                nxt = adj[v][idx]
                stack[-1] = (v, idx + 1)
                if not visited[nxt]:
                    visited[nxt] = True
                    stack.append((nxt, 0))
            else:
                stack.pop()
                order.append(v)

    comp_vis = [False] * n
    groups = 0
    # process in reverse finishing order
    for v in reversed(order):
        if comp_vis[v]:
            continue
        groups += 1
        # DFS on reversed graph to mark component
        st = [v]
        comp_vis[v] = True
        while st:
            x = st.pop()
            for y in adj_rev[x]:
                if not comp_vis[y]:
                    comp_vis[y] = True
                    st.append(y)

    print(groups)

if __name__ == "__main__":
    main()
```