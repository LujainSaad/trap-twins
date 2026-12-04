```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = iter(map(int, sys.stdin.buffer.read().split()))
    try:
        h = next(data)
    except StopIteration:
        return
    w = next(data)
    g = [[next(data) for _ in range(w)] for _ in range(h)]

    start_val = g[0][0]
    end_val = g[h-1][w-1]
    lo = max(start_val, end_val)
    hi = max(max(row) for row in g)

    dirs = ((1,0),(-1,0),(0,1),(0,-1))

    def reachable(th):
        if g[0][0] > th:
            return False
        visited = [bytearray(w) for _ in range(h)]
        dq = deque()
        dq.append((0,0))
        visited[0][0] = 1
        while dq:
            r,c = dq.popleft()
            if r == h-1 and c == w-1:
                return True
            for dr,dc in dirs:
                nr, nc = r+dr, c+dc
                if 0 <= nr < h and 0 <= nc < w and not visited[nr][nc] and g[nr][nc] <= th:
                    visited[nr][nc] = 1
                    dq.append((nr,nc))
        return False

    while lo < hi:
        mid = (lo + hi) // 2
        if reachable(mid):
            hi = mid
        else:
            lo = mid + 1

    print(lo)

if __name__ == "__main__":
    main()
```