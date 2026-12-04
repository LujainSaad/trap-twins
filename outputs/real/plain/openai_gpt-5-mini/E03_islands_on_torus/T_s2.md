```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer
    first = data.readline().split()
    if not first:
        return
    h = int(first[0]); w = int(first[1])
    grid = []
    for _ in range(h):
        line = data.readline().rstrip(b'\n').rstrip(b'\r')
        # ensure exact width (in case of stray whitespace)
        if len(line) != w:
            line = line.ljust(w, b'.')[:w]
        grid.append(line)
    visited = [bytearray(w) for _ in range(h)]
    HASH = 35  # ord('#')
    count = 0
    for r in range(h):
        row = grid[r]
        vrow = visited[r]
        for c in range(w):
            if row[c] == HASH and not vrow[c]:
                count += 1
                # iterative DFS
                stack = [(r, c)]
                vrow[c] = 1
                while stack:
                    cr, cc = stack.pop()
                    # neighbors with wrap-around
                    # up
                    nr = cr - 1
                    if nr < 0:
                        nr = h - 1
                    nc = cc
                    if not visited[nr][nc] and grid[nr][nc] == HASH:
                        visited[nr][nc] = 1
                        stack.append((nr, nc))
                    # down
                    nr = cr + 1
                    if nr >= h:
                        nr = 0
                    nc = cc
                    if not visited[nr][nc] and grid[nr][nc] == HASH:
                        visited[nr][nc] = 1
                        stack.append((nr, nc))
                    # left
                    nr = cr
                    nc = cc - 1
                    if nc < 0:
                        nc = w - 1
                    if not visited[nr][nc] and grid[nr][nc] == HASH:
                        visited[nr][nc] = 1
                        stack.append((nr, nc))
                    # right
                    nc = cc + 1
                    if nc >= w:
                        nc = 0
                    if not visited[nr][nc] and grid[nr][nc] == HASH:
                        visited[nr][nc] = 1
                        stack.append((nr, nc))
    sys.stdout.write(str(count) + "\n")

if __name__ == "__main__":
    main()
```