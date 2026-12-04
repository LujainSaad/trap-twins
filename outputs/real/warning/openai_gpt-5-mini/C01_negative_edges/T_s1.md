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
        u = int(next(it)) - 1
        v = int(next(it)) - 1
        w = int(next(it))
        edges.append((u, v, w))
    INF = 10**30
    dist = [INF] * n
    dist[0] = 0
    # Bellman-Ford
    for _ in range(n - 1):
        updated = False
        for u, v, w in edges:
            if dist[u] != INF:
                nd = dist[u] + w
                if nd < dist[v]:
                    dist[v] = nd
                    updated = True
        if not updated:
            break
    ans = dist[n-1]
    if ans >= INF//2:
        print(-1)
    else:
        print(ans)

if __name__ == "__main__":
    main()
```