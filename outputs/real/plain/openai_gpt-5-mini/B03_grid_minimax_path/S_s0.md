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
    g = [[next(it) for _ in range(w)] for _ in range(h)]

    INF = 10**30
    dist = [[INF] * w for _ in range(h)]
    dist[0][0] = g[0][0]
    heap = [(dist[0][0], 0, 0)]
    dirs = ((1,0),(-1,0),(0,1),(0,-1))
    target_r, target_c = h-1, w-1

    while heap:
        d, r, c = heapq.heappop(heap)
        if d != dist[r][c]:
            continue
        if r == target_r and c == target_c:
            print(d)
            return
        for dr, dc in dirs:
            nr, nc = r + dr, c + dc
            if 0 <= nr < h and 0 <= nc < w:
                nd = d + g[nr][nc]
                if nd < dist[nr][nc]:
                    dist[nr][nc] = nd
                    heapq.heappush(heap, (nd, nr, nc))

    # fallback (shouldn't be needed)
    print(dist[target_r][target_c])

if __name__ == "__main__":
    main()
```