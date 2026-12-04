```python
#!/usr/bin/env python3
import sys
from collections import deque
from array import array

def main():
    input = sys.stdin.readline
    line = input().split()
    if not line:
        return
    h = int(line[0]); w = int(line[1])
    grid = [input().rstrip('\n') for _ in range(h)]

    total = h * w
    dist = array('i', [-1]) * total
    dq = deque()
    start_idx = 0
    dist[start_idx] = 0
    dq.append(start_idx)

    target_idx = (h-1) * w + (w-1)
    # Quick check: start or target should be free per statement
    # BFS
    while dq:
        idx = dq.popleft()
        if idx == target_idx:
            break
        r = idx // w
        c = idx % w
        dnext = dist[idx] + 1
        # up
        if r > 0:
            ni = idx - w
            if dist[ni] == -1 and grid[r-1][c] == '.':
                dist[ni] = dnext
                dq.append(ni)
        # down
        if r + 1 < h:
            ni = idx + w
            if dist[ni] == -1 and grid[r+1][c] == '.':
                dist[ni] = dnext
                dq.append(ni)
        # left
        if c > 0:
            ni = idx - 1
            if dist[ni] == -1 and grid[r][c-1] == '.':
                dist[ni] = dnext
                dq.append(ni)
        # right
        if c + 1 < w:
            ni = idx + 1
            if dist[ni] == -1 and grid[r][c+1] == '.':
                dist[ni] = dnext
                dq.append(ni)

    ans = dist[target_idx]
    if ans == -1:
        print(-1)
    else:
        print(ans)

if __name__ == "__main__":
    main()
```