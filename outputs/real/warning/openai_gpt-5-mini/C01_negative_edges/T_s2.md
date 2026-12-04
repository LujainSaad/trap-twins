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
        updated = False
        for u, v, w in edges:
            du = dist[u]
            if du != INF:
                nv = du + w
                if nv < dist[v]:
                    dist[v] = nv
                    updated = True
        if not updated:
            break
    ans = dist[n]
    if ans >= INF//2:
        print(-1)
    else:
        print(ans)

if __name__ == "__main__":
    main()
```