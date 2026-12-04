```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    h = int(next(it))
    w = int(next(it))
    grid = []
    for _ in range(h):
        row = next(it).decode()
        # Ensure row length w (in case of whitespace handling)
        if len(row) != w:
            row = row[:w]
        grid.append(row)

    # BFS 8-directional
    sr = sc = 0
    tr = h - 1
    tc = w - 1
    if sr == tr and sc == tc:
        print(0)
        return

    # dist array initialized to -1
    dist = [[-1]*w for _ in range(h)]
    dq = deque()
    dist[sr][sc] = 0
    dq.append((sr, sc))
    # 8 directions
    dirs = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]
    while dq:
        r, c = dq.popleft()
        d = dist[r][c]
        for dr, dc in dirs:
            nr = r + dr
            nc = c + dc
            if 0 <= nr < h and 0 <= nc < w:
                if dist[nr][nc] == -1 and grid[nr][nc] == '.':
                    dist[nr][nc] = d + 1
                    if nr == tr and nc == tc:
                        print(dist[nr][nc])
                        return
                    dq.append((nr, nc))
    print(-1)

if __name__ == "__main__":
    main()
```