```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = sys.stdin.buffer
    first = data.readline()
    if not first:
        return
    h, w = map(int, first.split())
    grid = []
    for _ in range(h):
        # read a line and strip the trailing newline/carriage return
        row = data.readline().decode().rstrip('\n').rstrip('\r')
        # If line might be shorter due to trailing spaces/newlines, ensure length w
        # (input guarantees exact format, but be defensive)
        while len(row) < w:
            more = data.readline().decode().rstrip('\n').rstrip('\r')
            row += more
        grid.append(row)

    dist = [[-1] * w for _ in range(h)]
    dq = deque()
    dist[0][0] = 0
    dq.append((0, 0))
    dirs = ((1,0),(-1,0),(0,1),(0,-1))

    while dq:
        r, c = dq.popleft()
        if r == h - 1 and c == w - 1:
            break
        nd = dist[r][c] + 1
        for dr, dc in dirs:
            nr, nc = r + dr, c + dc
            if 0 <= nr < h and 0 <= nc < w and dist[nr][nc] == -1 and grid[nr][nc] == '.':
                dist[nr][nc] = nd
                dq.append((nr, nc))

    print(dist[h-1][w-1])

if __name__ == "__main__":
    main()
```