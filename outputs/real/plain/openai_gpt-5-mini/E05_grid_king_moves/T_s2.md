```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    h = int(data[0]); w = int(data[1])
    grid = data[2:2+h]

    # BFS with 8-directional moves
    dirs = [(1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)]
    dist = [[-1]*w for _ in range(h)]
    dq = deque()
    dist[0][0] = 0
    dq.append((0,0))

    while dq:
        x,y = dq.popleft()
        if x == h-1 and y == w-1:
            print(dist[x][y])
            return
        d1 = dist[x][y] + 1
        for dx,dy in dirs:
            nx, ny = x+dx, y+dy
            if 0 <= nx < h and 0 <= ny < w and dist[nx][ny] == -1 and grid[nx][ny] == '.':
                dist[nx][ny] = d1
                dq.append((nx, ny))

    print(-1)

if __name__ == "__main__":
    main()
```