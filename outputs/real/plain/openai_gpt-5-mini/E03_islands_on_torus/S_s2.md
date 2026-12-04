```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.readline().split()
    if not data:
        return
    h = int(data[0]); w = int(data[1])
    grid = []
    for _ in range(h):
        line = sys.stdin.buffer.readline().rstrip(b'\n\r')
        # Ensure length w (input guarantees this, but be safe)
        if len(line) != w:
            # If shorter, pad with dots; if longer, truncate
            if len(line) < w:
                line = line + b'.' * (w - len(line))
            else:
                line = line[:w]
        grid.append(bytearray(line))

    count = 0
    # ASCII: '#' == 35, '.' == 46
    for i in range(h):
        for j in range(w):
            if grid[i][j] == 35:  # found an unvisited oil cell
                count += 1
                # iterative DFS stack to mark the whole component
                stack = [(i, j)]
                grid[i][j] = 46
                while stack:
                    x, y = stack.pop()
                    # up
                    nx = x - 1
                    if nx >= 0 and grid[nx][y] == 35:
                        grid[nx][y] = 46
                        stack.append((nx, y))
                    # down
                    nx = x + 1
                    if nx < h and grid[nx][y] == 35:
                        grid[nx][y] = 46
                        stack.append((nx, y))
                    # left
                    ny = y - 1
                    if ny >= 0 and grid[x][ny] == 35:
                        grid[x][ny] = 46
                        stack.append((x, ny))
                    # right
                    ny = y + 1
                    if ny < w and grid[x][ny] == 35:
                        grid[x][ny] = 46
                        stack.append((x, ny))

    print(count)

if __name__ == "__main__":
    main()
```