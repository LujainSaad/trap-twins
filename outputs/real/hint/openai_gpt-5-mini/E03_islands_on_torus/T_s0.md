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
        line = sys.stdin.buffer.readline().rstrip(b'\n').strip()
        # Ensure line length w (in case of extra spaces)
        if len(line) != w:
            # If there are spaces or missing, take first w relevant chars
            # but normally input is well-formed.
            line = line[:w]
        grid.append(bytearray(line))

    islands = 0
    for r in range(h):
        row = grid[r]
        for c in range(w):
            if row[c] == 35:  # ord('#') == 35
                islands += 1
                # BFS to mark this island
                dq = deque()
                dq.append((r, c))
                row[c] = 46  # mark visited as '.' (ord('.') == 46)
                while dq:
                    rr, cc = dq.popleft()
                    # up
                    nr = rr - 1 if rr > 0 else h - 1
                    nc = cc
                    if grid[nr][nc] == 35:
                        grid[nr][nc] = 46
                        dq.append((nr, nc))
                    # down
                    nr = rr + 1 if rr + 1 < h else 0
                    nc = cc
                    if grid[nr][nc] == 35:
                        grid[nr][nc] = 46
                        dq.append((nr, nc))
                    # left
                    nr = rr
                    nc = cc - 1 if cc > 0 else w - 1
                    if grid[nr][nc] == 35:
                        grid[nr][nc] = 46
                        dq.append((nr, nc))
                    # right
                    nr = rr
                    nc = cc + 1 if cc + 1 < w else 0
                    if grid[nr][nc] == 35:
                        grid[nr][nc] = 46
                        dq.append((nr, nc))
    print(islands)

if __name__ == "__main__":
    main()
```