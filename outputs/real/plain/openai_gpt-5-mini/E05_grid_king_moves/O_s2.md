```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = sys.stdin.read().splitlines()
    if not data:
        return
    # first non-empty line contains h and w
    idx = 0
    while idx < len(data) and data[idx].strip() == "":
        idx += 1
    if idx >= len(data):
        return
    parts = data[idx].split()
    h = int(parts[0]); w = int(parts[1])
    idx += 1
    grid = []
    # read next h non-empty lines (but lines may be validly empty only if w==0 which can't happen)
    while len(grid) < h and idx < len(data):
        line = data[idx].rstrip("\n")
        if line == "" and w != 0:
            # skip blank lines
            idx += 1
            continue
        # if line could have spaces, take first w characters
        if len(line) < w:
            # pad? but per problem this shouldn't happen; just use line as is
            pass
        grid.append(line)
        idx += 1

    # BFS
    from collections import deque
    dist = [[-1]*w for _ in range(h)]
    dq = deque()
    dist[0][0] = 0
    dq.append((0,0))
    dirs = ((1,0),(-1,0),(0,1),(0,-1))
    while dq:
        r,c = dq.popleft()
        if r == h-1 and c == w-1:
            break
        for dr,dc in dirs:
            nr, nc = r+dr, c+dc
            if 0 <= nr < h and 0 <= nc < w:
                if dist[nr][nc] == -1 and grid[nr][nc] == '.':
                    dist[nr][nc] = dist[r][c] + 1
                    dq.append((nr,nc))
    print(dist[h-1][w-1])

if __name__ == "__main__":
    main()
```