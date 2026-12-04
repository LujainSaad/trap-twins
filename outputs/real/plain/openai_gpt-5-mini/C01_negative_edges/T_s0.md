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

    for _ in range(n - 1):
        changed = False
        for u, v, w in edges:
            if dist[u] != INF:
                new = dist[u] + w
                if new < dist[v]:
                    dist[v] = new
                    changed = True
        if not changed:
            break

    if dist[n-1] == INF:
        print(-1)
    else:
        print(dist[n-1])

if __name__ == "__main__":
    main()
```