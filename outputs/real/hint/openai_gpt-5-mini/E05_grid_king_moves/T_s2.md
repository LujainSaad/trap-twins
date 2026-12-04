```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = sys.stdin.readline().split()
    if not data:
        return
    h = int(data[0]); w = int(data[1])
    grid = []
    for _ in range(h):
        line = sys.stdin.readline().rstrip('\n')
        # strip only newline and possible trailing carriage returns; keep inner spaces if any
        line = line.strip()
        # If line could be empty due to extra newlines, keep reading until we have w chars
        while len(line) < w:
            more = sys.stdin.readline().strip()
            line += more
        grid.append(line)

    # BFS with 8 directions
    drs = (-1,-1,-1,0,0,1,1,1)
    dcs = (-1,0,1,-1,1,-1,0,1)

    dist = [[-1]*w for _ in range(h)]
    dq = deque()
    dist[0][0] = 0
    dq.append((0,0))
    target_r = h-1
    target_c = w-1

    while dq:
        r,c = dq.popleft()
        if r == target_r and c == target_c:
            break
        dnext = dist[r][c] + 1
        for dr,dc in zip(drs,dcs):
            nr = r + dr
            nc = c + dc
            if 0 <= nr < h and 0 <= nc < w:
                if dist[nr][nc] == -1 and grid[nr][nc] == '.':
                    dist[nr][nc] = dnext
                    dq.append((nr,nc))

    print(dist[target_r][target_c])

if __name__ == "__main__":
    main()
```