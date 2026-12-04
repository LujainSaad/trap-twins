```python
#!/usr/bin/env python3
import sys
from collections import deque
from array import array

def main():
    data = sys.stdin.buffer.read().splitlines()
    if not data:
        return
    first = data[0].decode().strip().split()
    h = int(first[0]); w = int(first[1])
    grid = []
    for i in range(1, 1 + h):
        # decode line and ensure length w
        line = data[i].decode().rstrip('\n')
        # If there are extra spaces, strip only newline; but problem gives exact format.
        if len(line) != w:
            line = line.strip()
        grid.append(line)

    target_idx = h * w - 1
    # Flattened distance array, initialized to -1
    dist = array('i', [-1]) * (h * w)
    dq = deque()
    dist[0] = 0
    dq.append(0)

    while dq:
        idx = dq.popleft()
        if idx == target_idx:
            break
        r = idx // w
        c = idx % w
        d = dist[idx]
        # neighbors: down, up, right, left
        nr = r + 1
        if nr < h:
            ni = nr * w + c
            if dist[ni] == -1 and grid[nr][c] == '.':
                dist[ni] = d + 1
                dq.append(ni)
        nr = r - 1
        if nr >= 0:
            ni = nr * w + c
            if dist[ni] == -1 and grid[nr][c] == '.':
                dist[ni] = d + 1
                dq.append(ni)
        nc = c + 1
        if nc < w:
            ni = r * w + nc
            if dist[ni] == -1 and grid[r][nc] == '.':
                dist[ni] = d + 1
                dq.append(ni)
        nc = c - 1
        if nc >= 0:
            ni = r * w + nc
            if dist[ni] == -1 and grid[r][nc] == '.':
                dist[ni] = d + 1
                dq.append(ni)

    print(dist[target_idx])

if __name__ == "__main__":
    main()
```