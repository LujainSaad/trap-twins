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
    adj = [[] for _ in range(n+1)]
    radj = [[] for _ in range(n+1)]
    for _ in range(m):
        u = next(it); v = next(it)
        adj[u].append(v)
        radj[v].append(u)

    visited = [False]*(n+1)
    order = []
    stack = []
    for s in range(1, n+1):
        if not visited[s]:
            visited[s] = True
            stack.append((s, 0))
            while stack:
                v, idx = stack[-1]
                if idx < len(adj[v]):
                    u = adj[v][idx]
                    stack[-1] = (v, idx+1)
                    if not visited[u]:
                        visited[u] = True
                        stack.append((u, 0))
                else:
                    stack.pop()
                    order.append(v)

    visited2 = [False]*(n+1)
    comp_count = 0
    for v in reversed(order):
        if not visited2[v]:
            comp_count += 1
            # DFS on reversed graph
            stack = [v]
            visited2[v] = True
            while stack:
                x = stack.pop()
                for y in radj[x]:
                    if not visited2[y]:
                        visited2[y] = True
                        stack.append(y)

    print(comp_count)

if __name__ == "__main__":
    main()
```