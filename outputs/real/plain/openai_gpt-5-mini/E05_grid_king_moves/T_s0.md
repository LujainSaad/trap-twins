```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = sys.stdin.buffer.readline().split()
    if not data:
        return
    h = int(data[0]); w = int(data[1])
    grid = []
    for _ in range(h):
        row = sys.stdin.buffer.readline().rstrip(b'\n\r')
        # ensure length w (in case of spaces/newlines)
        if len(row) != w:
            row = row.decode().strip()
        else:
            try:
                row = row.decode()
            except:
                row = row.decode()
        grid.append(row)

    # BFS with 8 directions
    if h == 0 or w == 0:
        print(-1)
        return
    if grid[0][0] == '#' or grid[h-1][w-1] == '#':
        print(-1)
        return
    if h == 1 and w == 1:
        print(0)
        return

    dist = [[-1]*w for _ in range(h)]
    dq = deque()
    dist[0][0] = 0
    dq.append((0,0))
    dirs = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]

    while dq:
        x,y = dq.popleft()
        d = dist[x][y]
        if x == h-1 and y == w-1:
            print(d)
            return
        for dx,dy in dirs:
            nx = x + dx
            ny = y + dy
            if 0 <= nx < h and 0 <= ny < w:
                if dist[nx][ny] == -1 and grid[nx][ny] == '.':
                    dist[nx][ny] = d + 1
                    dq.append((nx,ny))

    print(-1)

if __name__ == "__main__":
    main()
```