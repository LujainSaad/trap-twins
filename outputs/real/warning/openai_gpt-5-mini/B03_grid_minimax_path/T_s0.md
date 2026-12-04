```python
#!/usr/bin/env python3
import sys
import heapq

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    h = next(it)
    w = next(it)
    g = [[0]*w for _ in range(h)]
    for i in range(h):
        for j in range(w):
            g[i][j] = next(it)
    INF = 10**30
    dist = [[INF]*w for _ in range(h)]
    dist[0][0] = g[0][0]
    heap = [(dist[0][0], 0, 0)]
    while heap:
        cur, r, c = heapq.heappop(heap)
        if cur != dist[r][c]:
            continue
        if r == h-1 and c == w-1:
            print(cur)
            return
        nc = cur
        # explore neighbors
        if r > 0:
            v = max(cur, g[r-1][c])
            if v < dist[r-1][c]:
                dist[r-1][c] = v
                heapq.heappush(heap, (v, r-1, c))
        if r+1 < h:
            v = max(cur, g[r+1][c])
            if v < dist[r+1][c]:
                dist[r+1][c] = v
                heapq.heappush(heap, (v, r+1, c))
        if c > 0:
            v = max(cur, g[r][c-1])
            if v < dist[r][c-1]:
                dist[r][c-1] = v
                heapq.heappush(heap, (v, r, c-1))
        if c+1 < w:
            v = max(cur, g[r][c+1])
            if v < dist[r][c+1]:
                dist[r][c+1] = v
                heapq.heappush(heap, (v, r, c+1))
    # If while ends without early return, print final
    print(dist[h-1][w-1])

if __name__ == "__main__":
    main()
```