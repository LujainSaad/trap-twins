```python
#!/usr/bin/env python3
import sys
import heapq

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it)); m = int(next(it))
    adj = [[] for _ in range(n+1)]
    for _ in range(m):
        u = int(next(it)); v = int(next(it)); w = int(next(it))
        adj[u].append((v, w))
    INF = 10**30
    dist = [INF] * (n+1)
    dist[1] = 0
    hq = [(0, 1)]
    while hq:
        d, u = heapq.heappop(hq)
        if d != dist[u]:
            continue
        if u == n:
            break
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(hq, (nd, v))
    if dist[n] >= INF:
        print(-1)
    else:
        print(dist[n])

if __name__ == "__main__":
    main()
```