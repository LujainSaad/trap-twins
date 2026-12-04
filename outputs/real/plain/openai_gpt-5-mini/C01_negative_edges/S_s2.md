```python
#!/usr/bin/env python3
import sys
import heapq

def main():
    data = iter(map(int, sys.stdin.buffer.read().split()))
    try:
        n = next(data)
    except StopIteration:
        return
    m = next(data)
    adj = [[] for _ in range(n+1)]
    for _ in range(m):
        u = next(data); v = next(data); w = next(data)
        adj[u].append((v, w))

    INF = 10**30
    dist = [INF] * (n+1)
    dist[1] = 0
    pq = [(0, 1)]
    while pq:
        d, u = heapq.heappop(pq)
        if d != dist[u]:
            continue
        if u == n:
            break
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(pq, (nd, v))

    if dist[n] == INF:
        print(-1)
    else:
        print(dist[n])

if __name__ == "__main__":
    main()
```