```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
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
    res = dist[n]
    if res >= INF//2:
        print(-1)
    else:
        print(res)

if __name__ == "__main__":
    main()
```