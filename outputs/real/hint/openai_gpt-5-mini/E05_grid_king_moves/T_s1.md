```python
#!/usr/bin/env python3
import sys
from collections import deque
from array import array

def main():
    data = sys.stdin.buffer
    first = data.readline().split()
    if not first:
        return
    h = int(first[0]); w = int(first[1])
    grid = []
    for _ in range(h):
        row = data.readline().rstrip(b"\n\r")
        # Skip empty lines if any
        while len(row) == 0:
            row = data.readline().rstrip(b"\n\r")
        grid.append(row)

    # Represent distances in a flat array of 32-bit ints, -1 = unvisited
    n = h * w
    dist = array('i', [-1]) * n

    start = 0
    goal = n - 1
    # Sanity: ensure start and goal are free (problem guarantees this)
    DOT = ord('.')
    if grid[0][0] != DOT or grid[h-1][w-1] != DOT:
        print(-1)
        return

    dq = deque()
    dist[start] = 0
    dq.append(start)

    # 8 directions
    dirs = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]

    while dq:
        idx = dq.popleft()
        if idx == goal:
            print(dist[idx])
            return
        r = idx // w
        c = idx % w
        dnext = dist[idx] + 1
        for dr, dc in dirs:
            nr = r + dr
            nc = c + dc
            if 0 <= nr < h and 0 <= nc < w:
                nidx = nr * w + nc
                if dist[nidx] == -1 and grid[nr][nc] == DOT:
                    dist[nidx] = dnext
                    dq.append(nidx)

    # unreachable
    print(-1)

if __name__ == "__main__":
    main()
```