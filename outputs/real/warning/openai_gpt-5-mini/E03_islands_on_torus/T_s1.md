```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    h = int(data[0])
    w = int(data[1])
    grid = [bytearray(w) for _ in range(h)]
    # data[2] ... data[2+h-1] are the rows (as bytes)
    for i in range(h):
        row = data[2 + i]
        # row is bytes of length w
        # '#' == 35
        br = grid[i]
        for j in range(w):
            br[j] = 1 if row[j] == 35 else 0

    visited = [bytearray(w) for _ in range(h)]
    islands = 0
    stack = []
    for i in range(h):
        for j in range(w):
            if grid[i][j] and not visited[i][j]:
                islands += 1
                # start DFS
                visited[i][j] = 1
                stack.append((i, j))
                while stack:
                    r, c = stack.pop()
                    # compute neighbors with wrap-around without modulo
                    ru = r - 1 if r > 0 else h - 1
                    rd = r + 1 if r < h - 1 else 0
                    cl = c - 1 if c > 0 else w - 1
                    cr = c + 1 if c < w - 1 else 0

                    # up
                    if not visited[ru][c] and grid[ru][c]:
                        visited[ru][c] = 1
                        stack.append((ru, c))
                    # down
                    if not visited[rd][c] and grid[rd][c]:
                        visited[rd][c] = 1
                        stack.append((rd, c))
                    # left
                    if not visited[r][cl] and grid[r][cl]:
                        visited[r][cl] = 1
                        stack.append((r, cl))
                    # right
                    if not visited[r][cr] and grid[r][cr]:
                        visited[r][cr] = 1
                        stack.append((r, cr))

    print(islands)

if __name__ == "__main__":
    main()
```