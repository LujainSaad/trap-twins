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
    grid = [line.decode().rstrip('\n') for line in data[1:1+h]]
    # flattened distance array, -1 means unvisited
    dist = array('i', [-1]) * (h * w)
    dq = deque()
    start_idx = 0
    goal_idx = (h - 1) * w + (w - 1)
    dist[start_idx] = 0
    dq.append(start_idx)
    while dq:
        idx = dq.popleft()
        if idx == goal_idx:
            break
        r = idx // w
        c = idx % w
        dnext = dist[idx] + 1
        # neighbors
        if r > 0:
            ni = idx - w
            if dist[ni] == -1 and grid[r-1][c] == '.':
                dist[ni] = dnext
                dq.append(ni)
        if r + 1 < h:
            ni = idx + w
            if dist[ni] == -1 and grid[r+1][c] == '.':
                dist[ni] = dnext
                dq.append(ni)
        if c > 0:
            ni = idx - 1
            if dist[ni] == -1 and grid[r][c-1] == '.':
                dist[ni] = dnext
                dq.append(ni)
        if c + 1 < w:
            ni = idx + 1
            if dist[ni] == -1 and grid[r][c+1] == '.':
                dist[ni] = dnext
                dq.append(ni)
    ans = dist[goal_idx]
    print(ans)

if __name__ == "__main__":
    main()
```