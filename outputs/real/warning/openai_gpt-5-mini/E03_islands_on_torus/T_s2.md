```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = sys.stdin.buffer.read().splitlines()
    if not data:
        return
    first = data[0].decode().strip().split()
    if not first:
        return
    h = int(first[0]); w = int(first[1])
    grid = []
    for i in range(1, h+1):
        line = data[i].decode().rstrip('\n')
        # ensure length w
        if len(line) != w:
            # if there are spaces or extra, take first w chars
            line = line[:w]
        grid.append(line)
    visited = [bytearray(w) for _ in range(h)]
    count = 0
    for i in range(h):
        row = grid[i]
        for j in range(w):
            if row[j] == '#' and not visited[i][j]:
                count += 1
                # iterative DFS using stack
                stack = [(i,j)]
                visited[i][j] = 1
                while stack:
                    r,c = stack.pop()
                    # neighbors: up, down, left, right with wrap
                    # up
                    nr = (r - 1) % h
                    nc = c
                    if not visited[nr][nc] and grid[nr][nc] == '#':
                        visited[nr][nc] = 1
                        stack.append((nr,nc))
                    # down
                    nr = (r + 1) % h
                    nc = c
                    if not visited[nr][nc] and grid[nr][nc] == '#':
                        visited[nr][nc] = 1
                        stack.append((nr,nc))
                    # left
                    nr = r
                    nc = (c - 1) % w
                    if not visited[nr][nc] and grid[nr][nc] == '#':
                        visited[nr][nc] = 1
                        stack.append((nr,nc))
                    # right
                    nr = r
                    nc = (c + 1) % w
                    if not visited[nr][nc] and grid[nr][nc] == '#':
                        visited[nr][nc] = 1
                        stack.append((nr,nc))
    print(count)

if __name__ == "__main__":
    main()
```