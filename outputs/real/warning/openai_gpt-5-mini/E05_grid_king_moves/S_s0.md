```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = sys.stdin.buffer.read().splitlines()
    if not data:
        return
    first = data[0].split()
    h = int(first[0]); w = int(first[1])
    grid = [line.decode().rstrip() for line in data[1:1+h]]
    # BFS
    dist = [[-1]*w for _ in range(h)]
    dq = deque()
    dist[0][0] = 0
    dq.append((0,0))
    dirs = ((1,0),(-1,0),(0,1),(0,-1))
    while dq:
        r,c = dq.popleft()
        if r == h-1 and c == w-1:
            break
        dnext = dist[r][c] + 1
        for dr,dc in dirs:
            nr, nc = r+dr, c+dc
            if 0 <= nr < h and 0 <= nc < w:
                if dist[nr][nc] == -1 and grid[nr][nc] == '.':
                    dist[nr][nc] = dnext
                    dq.append((nr,nc))
    print(dist[h-1][w-1])

if __name__ == "__main__":
    main()
```