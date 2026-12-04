```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    m = int(next(it))
    edges = []
    for _ in range(m):
        u = int(next(it))
        v = int(next(it))
        w = int(next(it))
        edges.append((u, v, w))
    INF = 10**30
    dist = [INF] * (n + 1)
    dist[1] = 0
    # Bellman-Ford: relax n-1 times
    for _ in range(n - 1):
        updated = False
        for u, v, w in edges:
            du = dist[u]
            if du == INF:
                continue
            nd = du + w
            if nd < dist[v]:
                dist[v] = nd
                updated = True
        if not updated:
            break
    if dist[n] >= INF//2:
        print(-1)
    else:
        print(dist[n])

if __name__ == "__main__":
    main()
```