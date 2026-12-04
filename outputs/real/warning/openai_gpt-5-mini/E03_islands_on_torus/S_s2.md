```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = sys.stdin.buffer.readline().split()
    if not data:
        return
    h = int(data[0]); w = int(data[1])
    grid = []
    for _ in range(h):
        row = sys.stdin.buffer.readline().rstrip(b"\n\r")
        # If line might be shorter due to input issues, pad? but problem guarantees width w.
        grid.append(bytearray(row))

    count = 0
    stack = []
    for i in range(h):
        row = grid[i]
        for j in range(w):
            if row[j] == 35:  # ord('#') == 35
                count += 1
                # iterative DFS: mark and explore
                row[j] = 46  # ord('.') == 46
                stack.append((i, j))
                while stack:
                    x, y = stack.pop()
                    # neighbors
                    nx = x - 1
                    if nx >= 0 and grid[nx][y] == 35:
                        grid[nx][y] = 46
                        stack.append((nx, y))
                    nx = x + 1
                    if nx < h and grid[nx][y] == 35:
                        grid[nx][y] = 46
                        stack.append((nx, y))
                    ny = y - 1
                    if ny >= 0 and grid[x][ny] == 35:
                        grid[x][ny] = 46
                        stack.append((x, ny))
                    ny = y + 1
                    if ny < w and grid[x][ny] == 35:
                        grid[x][ny] = 46
                        stack.append((x, ny))

    print(count)

if __name__ == "__main__":
    main()
```