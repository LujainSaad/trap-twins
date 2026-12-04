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
    edges = []
    for _ in range(m):
        u = next(it)
        v = next(it)
        w = next(it)
        edges.append((u, v, w))
    INF = 10**30
    dist = [INF] * (n + 1)
    dist[1] = 0
    # Bellman-Ford
    for _ in range(n - 1):
        changed = False
        for u, v, w in edges:
            if dist[u] != INF:
                nd = dist[u] + w
                if nd < dist[v]:
                    dist[v] = nd
                    changed = True
        if not changed:
            break
    if dist[n] >= INF:
        print(-1)
    else:
        print(dist[n])

if __name__ == "__main__":
    main()
```