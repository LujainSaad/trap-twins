```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    h = int(next(it))
    w = int(next(it))
    grid = []
    for _ in range(h):
        row = next(it).decode()
        # ensure row length is w (in case of spaces, but problem doesn't have them)
        if len(row) != w:
            row = row.ljust(w)[:w]
        grid.append(row)

    start = 0
    target = (h - 1) * w + (w - 1)

    # BFS with 8 directions
    dirs = [(-1, -1), (-1, 0), (-1, 1),
            (0, -1),           (0, 1),
            (1, -1),  (1, 0),  (1, 1)]

    # visited as bytearray to save memory
    visited = bytearray(h * w)
    dq = deque()
    visited[start] = 1
    dq.append(start)
    steps = 0

    while dq:
        for _ in range(len(dq)):
            cur = dq.popleft()
            if cur == target:
                print(steps)
                return
            r = cur // w
            c = cur % w
            for dr, dc in dirs:
                nr = r + dr
                nc = c + dc
                if 0 <= nr < h and 0 <= nc < w:
                    nid = nr * w + nc
                    if not visited[nid] and grid[nr][nc] == '.':
                        visited[nid] = 1
                        dq.append(nid)
        steps += 1

    print(-1)

if __name__ == "__main__":
    main()
```