```python
#!/usr/bin/env python3
import sys
import heapq

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    m = next(it)
    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = next(it) - 1
        v = next(it) - 1
        w = next(it)
        adj[u].append((v, w))
    INF = 10**30
    dist = [INF] * n
    dist[0] = 0
    hq = [(0, 0)]  # (distance, node)
    visited = [False]*n
    while hq:
        d, u = heapq.heappop(hq)
        if d != dist[u]:
            continue
        if u == n-1:
            break
        # relax edges
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(hq, (nd, v))
    ans = dist[n-1]
    if ans >= INF:
        print(-1)
    else:
        print(ans)

if __name__ == "__main__":
    main()
```