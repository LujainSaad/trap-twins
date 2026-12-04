```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = sys.stdin.buffer.read().splitlines()
    if not data:
        return
    first = data[0].decode().strip().split()
    h = int(first[0]); w = int(first[1])
    grid = [line.decode().rstrip() for line in data[1:1+h]]

    # BFS
    dist = [[-1]*w for _ in range(h)]
    dq = deque()
    dist[0][0] = 0
    dq.append((0,0))
    dirs = ((1,0),(-1,0),(0,1),(0,-1))
    while dq:
        x,y = dq.popleft()
        if x == h-1 and y == w-1:
            break
        dnext = dist[x][y] + 1
        for dx,dy in dirs:
            nx, ny = x+dx, y+dy
            if 0 <= nx < h and 0 <= ny < w and dist[nx][ny] == -1 and grid[nx][ny] == '.':
                dist[nx][ny] = dnext
                dq.append((nx, ny))

    print(dist[h-1][w-1])

if __name__ == "__main__":
    main()
```