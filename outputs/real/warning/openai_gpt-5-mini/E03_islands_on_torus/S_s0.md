```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer
    first = data.readline().split()
    if not first:
        return
    h = int(first[0])
    w = int(first[1])
    grid = [bytearray(data.readline().rstrip(b'\n')) for _ in range(h)]

    SHA = 35  # ord('#')
    DOT = 46  # ord('.')
    count = 0
    # four directions
    dirs = ((1,0), (-1,0), (0,1), (0,-1))

    for i in range(h):
        row = grid[i]
        for j in range(w):
            if row[j] == SHA:
                count += 1
                # iterative DFS stack
                stack = [(i, j)]
                grid[i][j] = DOT
                while stack:
                    x, y = stack.pop()
                    for dx, dy in dirs:
                        nx = x + dx
                        ny = y + dy
                        if 0 <= nx < h and 0 <= ny < w and grid[nx][ny] == SHA:
                            grid[nx][ny] = DOT
                            stack.append((nx, ny))
    print(count)

if __name__ == "__main__":
    main()
```