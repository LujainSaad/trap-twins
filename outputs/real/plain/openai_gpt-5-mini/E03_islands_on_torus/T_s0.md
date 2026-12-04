```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = sys.stdin.buffer.read().splitlines()
    if not data:
        return
    h_w = data[0].strip().split()
    h = int(h_w[0])
    w = int(h_w[1])
    grid = [bytearray(data[i+1].strip()) for i in range(h)]

    islands = 0
    for r in range(h):
        row = grid[r]
        for c in range(w):
            if row[c] == ord('#'):
                islands += 1
                # BFS/DFS to mark component
                stack = [(r, c)]
                while stack:
                    rr, cc = stack.pop()
                    if grid[rr][cc] != ord('#'):
                        continue
                    grid[rr][cc] = ord('.')  # mark visited
                    # neighbors with wrap-around
                    up = rr - 1 if rr > 0 else h - 1
                    down = rr + 1 if rr + 1 < h else 0
                    left = cc - 1 if cc > 0 else w - 1
                    right = cc + 1 if cc + 1 < w else 0

                    if grid[up][cc] == ord('#'):
                        stack.append((up, cc))
                    if grid[down][cc] == ord('#'):
                        stack.append((down, cc))
                    if grid[rr][left] == ord('#'):
                        stack.append((rr, left))
                    if grid[rr][right] == ord('#'):
                        stack.append((rr, right))

    print(islands)

if __name__ == "__main__":
    main()
```