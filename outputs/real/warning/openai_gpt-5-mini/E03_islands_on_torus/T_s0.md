```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = sys.stdin.buffer
    first = data.readline().split()
    if not first:
        return
    h = int(first[0])
    w = int(first[1])
    grid = []
    for _ in range(h):
        line = data.readline().decode().rstrip('\n')
        # If line may be shorter due to trailing newline, ensure length w
        if len(line) < w:
            line = line + (" " * (w - len(line)))
        grid.append(line)

    visited = bytearray(h * w)
    count = 0
    # Use stack for DFS
    for r in range(h):
        row = grid[r]
        for c in range(w):
            if row[c] != '#' or visited[r * w + c]:
                continue
            # new island
            count += 1
            stack = [r * w + c]
            visited[r * w + c] = 1
            while stack:
                idx = stack.pop()
                rr, cc = divmod(idx, w)
                # neighbors with wrap
                # up
                nr = rr - 1
                if nr < 0:
                    nr = h - 1
                ni = nr * w + cc
                if not visited[ni] and grid[nr][cc] == '#':
                    visited[ni] = 1
                    stack.append(ni)
                # down
                nr = rr + 1
                if nr >= h:
                    nr = 0
                ni = nr * w + cc
                if not visited[ni] and grid[nr][cc] == '#':
                    visited[ni] = 1
                    stack.append(ni)
                # left
                nc = cc - 1
                if nc < 0:
                    nc = w - 1
                ni = rr * w + nc
                if not visited[ni] and grid[rr][nc] == '#':
                    visited[ni] = 1
                    stack.append(ni)
                # right
                nc = cc + 1
                if nc >= w:
                    nc = 0
                ni = rr * w + nc
                if not visited[ni] and grid[rr][nc] == '#':
                    visited[ni] = 1
                    stack.append(ni)
    print(count)

if __name__ == "__main__":
    main()
```