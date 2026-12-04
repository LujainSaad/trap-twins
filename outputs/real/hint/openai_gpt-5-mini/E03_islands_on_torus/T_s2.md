```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    it = iter(data)
    try:
        h = int(next(it))
        w = int(next(it))
    except StopIteration:
        return
    grid = []
    for _ in range(h):
        # next token should be a line of length w
        s = next(it)
        # If token might be shorter (unlikely), pad or handle, but assume correct input
        if len(s) != w:
            # If there are no spaces, but split removed nothing, try to adjust by reading raw lines:
            # Fallback: truncate or pad
            s = s.ljust(w, '.')[0:w]
        grid.append(s)
    visited = [bytearray(w) for _ in range(h)]
    islands = 0
    for r0 in range(h):
        row = grid[r0]
        visrow = visited[r0]
        for c0 in range(w):
            if visrow[c0]:
                continue
            if row[c0] != '#':
                continue
            # new island
            islands += 1
            # BFS/DFS from (r0,c0)
            dq = deque()
            visited[r0][c0] = 1
            dq.append((r0, c0))
            while dq:
                r, c = dq.pop()
                # neighbors: up, down, left, right with wrap
                # up
                nr = r-1 if r > 0 else h-1
                nc = c
                if not visited[nr][nc] and grid[nr][nc] == '#':
                    visited[nr][nc] = 1
                    dq.append((nr, nc))
                # down
                nr = r+1 if r+1 < h else 0
                nc = c
                if not visited[nr][nc] and grid[nr][nc] == '#':
                    visited[nr][nc] = 1
                    dq.append((nr, nc))
                # left
                nr = r
                nc = c-1 if c > 0 else w-1
                if not visited[nr][nc] and grid[nr][nc] == '#':
                    visited[nr][nc] = 1
                    dq.append((nr, nc))
                # right
                nr = r
                nc = c+1 if c+1 < w else 0
                if not visited[nr][nc] and grid[nr][nc] == '#':
                    visited[nr][nc] = 1
                    dq.append((nr, nc))
    print(islands)

if __name__ == "__main__":
    main()
```