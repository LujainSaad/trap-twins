```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer
    first = data.readline()
    if not first:
        return
    parts = first.split()
    if not parts:
        return
    h = int(parts[0]); w = int(parts[1])

    grid = []
    for _ in range(h):
        row = data.readline().rstrip(b'\r\n')
        # Ensure row has exactly w bytes (input guarantees this)
        grid.append(bytearray(row))

    count = 0
    stack = []
    for i in range(h):
        row = grid[i]
        for j in range(w):
            if row[j] == ord('#'):
                count += 1
                # start DFS
                row[j] = ord('.')  # mark visited
                stack.append((i, j))
                while stack:
                    r, c = stack.pop()
                    # neighbors: up, down, left, right
                    if r > 0 and grid[r-1][c] == ord('#'):
                        grid[r-1][c] = ord('.')
                        stack.append((r-1, c))
                    if r+1 < h and grid[r+1][c] == ord('#'):
                        grid[r+1][c] = ord('.')
                        stack.append((r+1, c))
                    if c > 0 and grid[r][c-1] == ord('#'):
                        grid[r][c-1] = ord('.')
                        stack.append((r, c-1))
                    if c+1 < w and grid[r][c+1] == ord('#'):
                        grid[r][c+1] = ord('.')
                        stack.append((r, c+1))

    print(count)

if __name__ == "__main__":
    main()
```