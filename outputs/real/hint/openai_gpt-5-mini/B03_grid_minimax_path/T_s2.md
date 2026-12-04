```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    it = iter(data)
    try:
        h = next(it)
    except StopIteration:
        return
    w = next(it)
    g = [[next(it) for _ in range(w)] for _ in range(h)]

    vals = sorted({v for row in g for v in row})

    def possible(T):
        if g[0][0] > T or g[h-1][w-1] > T:
            return False
        q = deque()
        visited = [bytearray(w) for _ in range(h)]
        q.append((0,0))
        visited[0][0] = 1
        while q:
            r,c = q.popleft()
            if r == h-1 and c == w-1:
                return True
            if r > 0:
                nr, nc = r-1, c
                if not visited[nr][nc] and g[nr][nc] <= T:
                    visited[nr][nc] = 1
                    q.append((nr,nc))
            if r+1 < h:
                nr, nc = r+1, c
                if not visited[nr][nc] and g[nr][nc] <= T:
                    visited[nr][nc] = 1
                    q.append((nr,nc))
            if c > 0:
                nr, nc = r, c-1
                if not visited[nr][nc] and g[nr][nc] <= T:
                    visited[nr][nc] = 1
                    q.append((nr,nc))
            if c+1 < w:
                nr, nc = r, c+1
                if not visited[nr][nc] and g[nr][nc] <= T:
                    visited[nr][nc] = 1
                    q.append((nr,nc))
        return False

    lo, hi = 0, len(vals)-1
    ans = vals[-1]
    while lo <= hi:
        mid = (lo + hi) // 2
        if possible(vals[mid]):
            ans = vals[mid]
            hi = mid - 1
        else:
            lo = mid + 1

    print(ans)

if __name__ == "__main__":
    main()
```