```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    h = next(it); w = next(it)
    g = [[0]*w for _ in range(h)]
    maxv = 0
    for i in range(h):
        for j in range(w):
            v = next(it)
            g[i][j] = v
            if v > maxv:
                maxv = v

    start_val = g[0][0]
    end_val = g[h-1][w-1]
    lo = max(start_val, end_val)
    hi = maxv

    dirs = ((1,0),(-1,0),(0,1),(0,-1))

    def can(th):
        if g[0][0] > th:
            return False
        visited = [[False]*w for _ in range(h)]
        dq = deque()
        dq.append((0,0))
        visited[0][0] = True
        while dq:
            r,c = dq.popleft()
            if r == h-1 and c == w-1:
                return True
            for dr,dc in dirs:
                nr, nc = r+dr, c+dc
                if 0 <= nr < h and 0 <= nc < w and not visited[nr][nc] and g[nr][nc] <= th:
                    visited[nr][nc] = True
                    dq.append((nr,nc))
        return False

    # binary search minimal threshold
    while lo < hi:
        mid = (lo + hi) // 2
        if can(mid):
            hi = mid
        else:
            lo = mid + 1

    print(lo)

if __name__ == "__main__":
    main()
```