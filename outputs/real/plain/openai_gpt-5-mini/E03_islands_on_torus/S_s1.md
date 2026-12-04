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
    grid = [bytearray(next(it).rstrip()) for _ in range(h)]

    COUNT = 0
    HASH = ord('#')
    DOT = ord('.')
    for i in range(h):
        row = grid[i]
        for j in range(w):
            if row[j] == HASH:
                COUNT += 1
                # iterative DFS
                stack = [(i, j)]
                while stack:
                    x, y = stack.pop()
                    if grid[x][y] != HASH:
                        continue
                    grid[x][y] = DOT
                    # neighbors: up, down, left, right
                    if x > 0 and grid[x-1][y] == HASH:
                        stack.append((x-1, y))
                    if x+1 < h and grid[x+1][y] == HASH:
                        stack.append((x+1, y))
                    if y > 0 and grid[x][y-1] == HASH:
                        stack.append((x, y-1))
                    if y+1 < w and grid[x][y+1] == HASH:
                        stack.append((x, y+1))
    sys.stdout.write(str(COUNT))

if __name__ == "__main__":
    main()
```