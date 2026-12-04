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
    dist[0][0] = g[0][0]
    heap = [(dist[0][0], 0, 0)]
    dirs = ((1,0),(-1,0),(0,1),(0,-1))

    while heap:
        d, r, c = heapq.heappop(heap)
        if d != dist[r][c]:
            continue
        if r == h-1 and c == w-1:
            # reached target with minimal distance
            print(d)
            return
        for dr, dc in dirs:
            nr, nc = r+dr, c+dc
            if 0 <= nr < h and 0 <= nc < w:
                nd = d + g[nr][nc]
                if nd < dist[nr][nc]:
                    dist[nr][nc] = nd
                    heapq.heappush(heap, (nd, nr, nc))

    # fallback (should have returned earlier)
    print(dist[h-1][w-1])

if __name__ == "__main__":
    main()
```