```python
#!/usr/bin/env python3
import sys
import heapq

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    h = next(it); w = next(it)
    n = h * w
    g = [0] * n
    for i in range(n):
        g[i] = next(it)
    INF = 10**30
    dist = [INF] * n
    start = 0
    target = n - 1
    dist[start] = g[start]
    pq = [(dist[start], start)]
    # directions: up, down, left, right
    while pq:
        d, u = heapq.heappop(pq)
        if d != dist[u]:
            continue
        if u == target:
            print(d)
            return
        r = u // w
        c = u % w
        nd = d + 0  # alias
        # up
        if r > 0:
            v = u - w
            newd = d + g[v]
            if newd < dist[v]:
                dist[v] = newd
                heapq.heappush(pq, (newd, v))
        # down
        if r + 1 < h:
            v = u + w
            newd = d + g[v]
            if newd < dist[v]:
                dist[v] = newd
                heapq.heappush(pq, (newd, v))
        # left
        if c > 0:
            v = u - 1
            newd = d + g[v]
            if newd < dist[v]:
                dist[v] = newd
                heapq.heappush(pq, (newd, v))
        # right
        if c + 1 < w:
            v = u + 1
            newd = d + g[v]
            if newd < dist[v]:
                dist[v] = newd
                heapq.heappush(pq, (newd, v))
    # if loop ends without early return
    print(dist[target])

if __name__ == "__main__":
    main()
```