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
    g = [[] for _ in range(n+1)]
    gr = [[] for _ in range(n+1)]
    for _ in range(m):
        u = next(it); v = next(it)
        g[u].append(v)
        gr[v].append(u)

    visited = [False] * (n+1)
    order = []

    # iterative DFS to get finish order
    for s in range(1, n+1):
        if visited[s]:
            continue
        stack = [(s, False)]
        while stack:
            v, done = stack.pop()
            if done:
                order.append(v)
                continue
            if visited[v]:
                continue
            visited[v] = True
            stack.append((v, True))
            for u in g[v]:
                if not visited[u]:
                    stack.append((u, False))

    # second pass on reversed graph
    visited = [False] * (n+1)
    comp_count = 0
    for v in reversed(order):
        if visited[v]:
            continue
        comp_count += 1
        # iterative DFS on reversed graph to mark component
        stack = [v]
        visited[v] = True
        while stack:
            x = stack.pop()
            for u in gr[x]:
                if not visited[u]:
                    visited[u] = True
                    stack.append(u)

    print(comp_count)

if __name__ == "__main__":
    main()
```