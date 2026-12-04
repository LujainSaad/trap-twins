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
    g = [[0]*w for _ in range(h)]
    for i in range(h):
        for j in range(w):
            g[i][j] = next(it)
    INF = 10**30
    dist = [[INF]*w for _ in range(h)]
    start_cost = g[0][0]
    dist[0][0] = start_cost
    pq = [(start_cost, 0, 0)]
    dirs = [(1,0),(-1,0),(0,1),(0,-1)]
    while pq:
        cost, r, c = heapq.heappop(pq)
        if cost != dist[r][c]:
            continue
        if r == h-1 and c == w-1:
            print(cost)
            return
        for dr, dc in dirs:
            nr, nc = r+dr, c+dc
            if 0 <= nr < h and 0 <= nc < w:
                ncst = cost if cost >= g[nr][nc] else g[nr][nc]
                if ncst < dist[nr][nc]:
                    dist[nr][nc] = ncst
                    heapq.heappush(pq, (ncst, nr, nc))
    # In case single cell or unreachable (grid is always connected so reach)
    print(dist[h-1][w-1])

if __name__ == "__main__":
    main()
```