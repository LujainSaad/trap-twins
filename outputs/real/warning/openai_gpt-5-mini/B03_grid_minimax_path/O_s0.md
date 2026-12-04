```python
#!/usr/bin/env python3
import sys
import heapq

def main():
    data = sys.stdin.buffer.read().split()
    it = iter(data)
    try:
        h = int(next(it))
    except StopIteration:
        return
    w = int(next(it))
    g = [[0]*w for _ in range(h)]
    for i in range(h):
        for j in range(w):
            g[i][j] = int(next(it))

    # Dijkstra on grid where node cost = g[r][c]
    INF = 10**30
    dist = [[INF]*w for _ in range(h)]
    dist[0][0] = g[0][0]
    heap = [(dist[0][0], 0, 0)]
    push = heapq.heappush
    pop = heapq.heappop
    # neighbor deltas
    neigh = ((1,0),(-1,0),(0,1),(0,-1))

    while heap:
        d, r, c = pop(heap)
        if d != dist[r][c]:
            continue
        if r == h-1 and c == w-1:
            # reached target with minimal distance
            print(d)
            return
        nd_base = d
        for dr, dc in neigh:
            nr = r + dr
            nc = c + dc
            if 0 <= nr < h and 0 <= nc < w:
                nd = nd_base + g[nr][nc]
                if nd < dist[nr][nc]:
                    dist[nr][nc] = nd
                    push(heap, (nd, nr, nc))

    # If loop ends (shouldn't for connected grid), print distance
    print(dist[h-1][w-1])

if __name__ == "__main__":
    main()
```