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
    grid = [bytearray(data.readline().rstrip()) for _ in range(h)]

    islands = 0
    for i in range(h):
        row = grid[i]
        for j in range(w):
            if row[j] == ord('#'):
                islands += 1
                # iterative DFS stack
                stack = [(i, j)]
                # mark visited by setting to '.'
                grid[i][j] = ord('.')
                while stack:
                    x, y = stack.pop()
                    # neighbors
                    if x > 0 and grid[x-1][y] == ord('#'):
                        grid[x-1][y] = ord('.')
                        stack.append((x-1, y))
                    if x+1 < h and grid[x+1][y] == ord('#'):
                        grid[x+1][y] = ord('.')
                        stack.append((x+1, y))
                    if y > 0 and grid[x][y-1] == ord('#'):
                        grid[x][y-1] = ord('.')
                        stack.append((x, y-1))
                    if y+1 < w and grid[x][y+1] == ord('#'):
                        grid[x][y+1] = ord('.')
                        stack.append((x, y+1))
    print(islands)

if __name__ == "__main__":
    main()
```