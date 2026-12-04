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
        line = next(it).decode()
        # ensure length w (in case of no whitespace between lines, but normally ok)
        if len(line) != w:
            line = line[:w]
        grid.append(line)

    visited = bytearray(h * w)
    q = deque()
    islands = 0

    for r in range(h):
        row = grid[r]
        base = r * w
        for c in range(w):
            idx = base + c
            if visited[idx] or row[c] != '#':
                continue
            # new island
            islands += 1
            visited[idx] = 1
            q.append(idx)
            while q:
                cur = q.popleft()
                cr = cur // w
                cc = cur % w
                # neighbors with wrap
                # up
                nr = (cr - 1) % h
                nc = cc
                nidx = nr * w + nc
                if not visited[nidx] and grid[nr][nc] == '#':
                    visited[nidx] = 1
                    q.append(nidx)
                # down
                nr = (cr + 1) % h
                nc = cc
                nidx = nr * w + nc
                if not visited[nidx] and grid[nr][nc] == '#':
                    visited[nidx] = 1
                    q.append(nidx)
                # left
                nr = cr
                nc = (cc - 1) % w
                nidx = nr * w + nc
                if not visited[nidx] and grid[nr][nc] == '#':
                    visited[nidx] = 1
                    q.append(nidx)
                # right
                nr = cr
                nc = (cc + 1) % w
                nidx = nr * w + nc
                if not visited[nidx] and grid[nr][nc] == '#':
                    visited[nidx] = 1
                    q.append(nidx)

    print(islands)

if __name__ == "__main__":
    main()
```