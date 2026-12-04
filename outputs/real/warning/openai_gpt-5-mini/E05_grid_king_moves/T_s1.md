```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = sys.stdin.buffer.read().splitlines()
    if not data:
        return
    first = data[0].strip().split()
    h = int(first[0])
    w = int(first[1])
    grid = []
    for i in range(1, 1 + h):
        line = data[i].decode().rstrip('\n')
        # In case of missing characters or spaces, take only first w chars
        if len(line) < w:
            # pad? but problem guarantees exact
            line = line.ljust(w, '#')
        grid.append(line)
    # BFS 8-directions
    start = (0, 0)
    goal = (h - 1, w - 1)
    if start == goal:
        print(0)
        return
    if grid[0][0] == '#' or grid[goal[0]][goal[1]] == '#':
        print(-1)
        return
    dist = [[-1] * w for _ in range(h)]
    dq = deque()
    dq.append((0, 0))
    dist[0][0] = 0
    dirs = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]
    while dq:
        x,y = dq.popleft()
        d = dist[x][y]
        for dx,dy in dirs:
            nx = x + dx
            ny = y + dy
            if 0 <= nx < h and 0 <= ny < w:
                if grid[nx][ny] == '.' and dist[nx][ny] == -1:
                    dist[nx][ny] = d + 1
                    if (nx,ny) == goal:
                        print(dist[nx][ny])
                        return
                    dq.append((nx,ny))
    print(-1)

if __name__ == "__main__":
    main()
```