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
    grid = [bytearray(data.readline().rstrip(b'\n\r')) for _ in range(h)]
    # Ensure each row has length w (in case of missing trailing newline)
    for i in range(h):
        if len(grid[i]) < w:
            # pad if necessary (shouldn't happen in valid input)
            grid[i].extend(b'.' * (w - len(grid[i])))

    cnt = 0
    HASH = ord('#')
    DOT = ord('.')
    for i in range(h):
        row = grid[i]
        for j in range(w):
            if row[j] == HASH:
                cnt += 1
                dq = deque()
                dq.append((i, j))
                grid[i][j] = DOT
                while dq:
                    x, y = dq.popleft()
                    # neighbors: up, down, left, right
                    nx = x - 1; ny = y
                    if nx >= 0 and grid[nx][ny] == HASH:
                        grid[nx][ny] = DOT
                        dq.append((nx, ny))
                    nx = x + 1; ny = y
                    if nx < h and grid[nx][ny] == HASH:
                        grid[nx][ny] = DOT
                        dq.append((nx, ny))
                    nx = x; ny = y - 1
                    if ny >= 0 and grid[nx][ny] == HASH:
                        grid[nx][ny] = DOT
                        dq.append((nx, ny))
                    nx = x; ny = y + 1
                    if ny < w and grid[nx][ny] == HASH:
                        grid[nx][ny] = DOT
                        dq.append((nx, ny))
    print(cnt)

if __name__ == "__main__":
    main()
```