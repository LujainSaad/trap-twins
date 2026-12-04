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
    # read grid flattened
    g = [next(it) for _ in range(h * w)]
    n = h * w
    INF = 10**30
    dist = [INF] * n
    start = 0
    target = n - 1
    dist[start] = g[start]
    heap = [(dist[start], start)]
    while heap:
        d, u = heapq.heappop(heap)
        if d != dist[u]:
            continue
        if u == target:
            break
        r = u // w
        c = u % w
        # neighbors
        if r > 0:
            v = u - w
            nd = d + g[v]
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(heap, (nd, v))
        if r + 1 < h:
            v = u + w
            nd = d + g[v]
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(heap, (nd, v))
        if c > 0:
            v = u - 1
            nd = d + g[v]
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(heap, (nd, v))
        if c + 1 < w:
            v = u + 1
            nd = d + g[v]
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(heap, (nd, v))
    print(dist[target])

if __name__ == "__main__":
    main()
```