```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it); m = next(it)
    g = [[] for _ in range(n+1)]
    rg = [[] for _ in range(n+1)]
    for _ in range(m):
        u = next(it); v = next(it)
        g[u].append(v)
        rg[v].append(u)

    visited = [False] * (n+1)
    order = []
    for i in range(1, n+1):
        if not visited[i]:
            stack = [(i, 0)]
            visited[i] = True
            while stack:
                v, idx = stack[-1]
                if idx < len(g[v]):
                    u = g[v][idx]
                    stack[-1] = (v, idx+1)
                    if not visited[u]:
                        visited[u] = True
                        stack.append((u, 0))
                else:
                    order.append(v)
                    stack.pop()

    visited2 = [False] * (n+1)
    comp_count = 0
    for v in reversed(order):
        if not visited2[v]:
            comp_count += 1
            stack = [v]
            visited2[v] = True
            while stack:
                x = stack.pop()
                for y in rg[x]:
                    if not visited2[y]:
                        visited2[y] = True
                        stack.append(y)

    print(comp_count)

if __name__ == "__main__":
    main()
```