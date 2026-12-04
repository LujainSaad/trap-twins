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
    grid = []
    for i in range(1, 1 + h):
        line = data[i].decode().rstrip()
        # ensure length w
        if len(line) < w:
            line = line + (" " * (w - len(line)))
        grid.append(line)

    # BFS
    if h == 0 or w == 0:
        print(-1)
        return
    # start and goal are guaranteed free
    sr, sc = 0, 0
    tr, tc = h - 1, w - 1
    if sr == tr and sc == tc:
        print(0)
        return

    visited = [bytearray(w) for _ in range(h)]
    dq = deque()
    dq.append((sr, sc, 0))
    visited[sr][sc] = 1
    dirs = ((1,0),(-1,0),(0,1),(0,-1))

    while dq:
        r, c, d = dq.popleft()
        nd = d + 1
        for dr, dc in dirs:
            nr = r + dr
            nc = c + dc
            if 0 <= nr < h and 0 <= nc < w:
                if visited[nr][nc]:
                    continue
                if grid[nr][nc] == '#':
                    continue
                if nr == tr and nc == tc:
                    print(nd)
                    return
                visited[nr][nc] = 1
                dq.append((nr, nc, nd))
    print(-1)

if __name__ == "__main__":
    main()
```