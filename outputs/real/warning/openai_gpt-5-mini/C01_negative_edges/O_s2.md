```python
#!/usr/bin/env python3
import sys
import heapq

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    m = int(next(it))
    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = int(next(it)) - 1
        v = int(next(it)) - 1
        w = int(next(it))
        adj[u].append((v, w))
    INF = 10**30
    dist = [INF] * n
    dist[0] = 0
    pq = [(0, 0)]  # (distance, node)
    while pq:
        d, u = heapq.heappop(pq)
        if d != dist[u]:
            continue
        if u == n-1:
            break
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    if dist[n-1] >= INF:
        print(-1)
    else:
        print(dist[n-1])

if __name__ == "__main__":
    main()
```