```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    it = iter(data)
    h = int(next(it))
    w = int(next(it))
    grid = []
    for _ in range(h):
        row = list(next(it).strip())
        # If row length might be less due to splitting, pad or read differently.
        # But per problem each line has exactly w characters.
        if len(row) != w:
            # If whitespace splitting removed spaces, rebuild from raw input (fallback)
            # However problem guarantees no spaces inside rows, so this shouldn't trigger.
            row = row + ['#'] * (w - len(row))
        grid.append(row)

    start = (0, 0)
    goal = (h - 1, w - 1)
    if grid[0][0] == '#' or grid[goal[0]][goal[1]] == '#':
        print(-1)
        return
    if start == goal:
        print(0)
        return

    dist = [[-1]*w for _ in range(h)]
    dq = deque()
    dq.append(start)
    dist[0][0] = 0
    dirs = [(1,0),(-1,0),(0,1),(0,-1)]

    while dq:
        r,c = dq.popleft()
        d = dist[r][c]
        for dr,dc in dirs:
            nr, nc = r+dr, c+dc
            if 0 <= nr < h and 0 <= nc < w and grid[nr][nc] == '.' and dist[nr][nc] == -1:
                dist[nr][nc] = d + 1
                if (nr, nc) == goal:
                    print(dist[nr][nc])
                    return
                dq.append((nr,nc))

    print(-1)

if __name__ == "__main__":
    main()
```