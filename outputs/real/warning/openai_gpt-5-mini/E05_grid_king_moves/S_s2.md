```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = sys.stdin.buffer
    first = data.readline().split()
    if not first:
        return
    h = int(first[0]); w = int(first[1])
    grid = []
    for _ in range(h):
        row = data.readline().rstrip(b'\r\n')
        # If line shorter (shouldn't happen), pad or read further; assume valid input.
        grid.append(row)

    # BFS level-order without storing distances per cell.
    visited = [bytearray(w) for _ in range(h)]
    q = deque()
    start = 0
    target = h * w - 1
    q.append(start)
    visited[0][0] = 1
    steps = 0

    if start == target:
        print(0)
        return

    # directions: up, down, left, right
    dirs = (-1, 1, 0, 0)
    dirc = (0, 0, -1, 1)

    while q:
        for _ in range(len(q)):
            pos = q.popleft()
            r = pos // w
            c = pos % w
            # check neighbors
            for k in range(4):
                nr = r + dirs[k]
                nc = c + dirc[k]
                if 0 <= nr < h and 0 <= nc < w:
                    if visited[nr][nc]:
                        continue
                    if grid[nr][nc] != b'.'[0]:
                        continue
                    if nr == h-1 and nc == w-1:
                        print(steps + 1)
                        return
                    visited[nr][nc] = 1
                    q.append(nr * w + nc)
        steps += 1

    print(-1)

if __name__ == "__main__":
    main()
```