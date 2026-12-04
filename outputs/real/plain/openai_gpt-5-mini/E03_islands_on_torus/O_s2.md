```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().splitlines()
    if not data:
        return
    parts = data[0].split()
    h = int(parts[0]); w = int(parts[1])
    grid = [list(data[i+1].decode().rstrip()) for i in range(h)]
    cnt = 0
    for i in range(h):
        for j in range(w):
            if grid[i][j] == '#':
                cnt += 1
                stack = [(i, j)]
                grid[i][j] = '.'
                while stack:
                    x, y = stack.pop()
                    if x+1 < h and grid[x+1][y] == '#':
                        grid[x+1][y] = '.'
                        stack.append((x+1, y))
                    if x-1 >= 0 and grid[x-1][y] == '#':
                        grid[x-1][y] = '.'
                        stack.append((x-1, y))
                    if y+1 < w and grid[x][y+1] == '#':
                        grid[x][y+1] = '.'
                        stack.append((x, y+1))
                    if y-1 >= 0 and grid[x][y-1] == '#':
                        grid[x][y-1] = '.'
                        stack.append((x, y-1))
    print(cnt)

if __name__ == "__main__":
    main()
```