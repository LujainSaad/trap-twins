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
    g = [[next(it) for _ in range(w)] for __ in range(h)]

    INF = 10**30
    dist = [[INF]*w for _ in range(h)]
    dist[0][0] = g[0][0]
    pq = [(dist[0][0], 0, 0)]
    dirs = ((1,0),(-1,0),(0,1),(0,-1))

    while pq:
        cost, r, c = heapq.heappop(pq)
        if cost != dist[r][c]:
            continue
        if r == h-1 and c == w-1:
            # reached destination with minimal possible max height
            print(cost)
            return
        for dr, dc in dirs:
            nr, nc = r+dr, c+dc
            if 0 <= nr < h and 0 <= nc < w:
                nc_cost = cost if cost >= g[nr][nc] else g[nr][nc]
                if nc_cost < dist[nr][nc]:
                    dist[nr][nc] = nc_cost
                    heapq.heappush(pq, (nc_cost, nr, nc))

    # In case while loop ends without early return (shouldn't happen for connected grid),
    # print the stored value.
    print(dist[h-1][w-1])

if __name__ == "__main__":
    main()
```