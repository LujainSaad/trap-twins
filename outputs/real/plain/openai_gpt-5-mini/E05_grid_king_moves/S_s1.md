```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    input = sys.stdin.readline
    first = input().split()
    if not first:
        return
    h = int(first[0]); w = int(first[1])
    grid = [input().rstrip('\n') for _ in range(h)]
    # BFS
    dist = [[-1]*w for _ in range(h)]
    dq = deque()
    dist[0][0] = 0
    dq.append((0, 0))
    while dq:
        r, c = dq.popleft()
        if r == h-1 and c == w-1:
            print(dist[r][c])
            return
        nd = dist[r][c] + 1
        if r > 0 and grid[r-1][c] == '.' and dist[r-1][c] == -1:
            dist[r-1][c] = nd
            dq.append((r-1, c))
        if r+1 < h and grid[r+1][c] == '.' and dist[r+1][c] == -1:
            dist[r+1][c] = nd
            dq.append((r+1, c))
        if c > 0 and grid[r][c-1] == '.' and dist[r][c-1] == -1:
            dist[r][c-1] = nd
            dq.append((r, c-1))
        if c+1 < w and grid[r][c+1] == '.' and dist[r][c+1] == -1:
            dist[r][c+1] = nd
            dq.append((r, c+1))
    print(-1)

if __name__ == "__main__":
    main()
```