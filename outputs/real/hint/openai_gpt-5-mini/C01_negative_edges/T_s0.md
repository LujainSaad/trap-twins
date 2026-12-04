```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it); m = next(it)
    edges = []
    for _ in range(m):
        u = next(it); v = next(it); w = next(it)
        edges.append((u-1, v-1, w))
    INF = 10**30
    dist = [INF]*n
    dist[0] = 0
    for _ in range(n-1):
        changed = False
        for u,v,w in edges:
            if dist[u] == INF:
                continue
            nd = dist[u] + w
            if nd < dist[v]:
                dist[v] = nd
                changed = True
        if not changed:
            break
    if dist[n-1] >= INF:
        print(-1)
    else:
        print(dist[n-1])

if __name__ == "__main__":
    main()
```