```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    h = int(next(it))
    w = int(next(it))
    lines = [next(it) for _ in range(h)]
    grid = [bytearray(line) for line in lines]
    HASH = ord('#')
    DOT = ord('.')
    count = 0
    for i in range(h):
        for j in range(w):
            if grid[i][j] == HASH:
                count += 1
                # iterative DFS
                stack = [(i, j)]
                grid[i][j] = DOT
                while stack:
                    x, y = stack.pop()
                    # neighbors: up, down, left, right
                    if x > 0 and grid[x-1][y] == HASH:
                        grid[x-1][y] = DOT
                        stack.append((x-1, y))
                    if x+1 < h and grid[x+1][y] == HASH:
                        grid[x+1][y] = DOT
                        stack.append((x+1, y))
                    if y > 0 and grid[x][y-1] == HASH:
                        grid[x][y-1] = DOT
                        stack.append((x, y-1))
                    if y+1 < w and grid[x][y+1] == HASH:
                        grid[x][y+1] = DOT
                        stack.append((x, y+1))
    print(count)

if __name__ == "__main__":
    main()
```