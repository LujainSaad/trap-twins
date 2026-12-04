```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer
    line = data.readline()
    if not line:
        return
    h_w = line.split()
    if not h_w:
        return
    h = int(h_w[0]); w = int(h_w[1])

    grid = []
    for _ in range(h):
        row = data.readline().rstrip(b'\r\n')
        # If row length differs, adjust (shouldn't normally happen)
        if len(row) < w:
            row = row.ljust(w, b'.')
        elif len(row) > w:
            row = row[:w]
        grid.append(bytearray(row))

    count = 0
    for i in range(h):
        row = grid[i]
        for j in range(w):
            if row[j] == ord('#'):
                count += 1
                # iterative DFS
                stack = [(i, j)]
                row[j] = ord('.')  # mark visited
                while stack:
                    x, y = stack.pop()
                    # check neighbors
                    if x-1 >= 0 and grid[x-1][y] == ord('#'):
                        grid[x-1][y] = ord('.')
                        stack.append((x-1, y))
                    if x+1 < h and grid[x+1][y] == ord('#'):
                        grid[x+1][y] = ord('.')
                        stack.append((x+1, y))
                    if y-1 >= 0 and grid[x][y-1] == ord('#'):
                        grid[x][y-1] = ord('.')
                        stack.append((x, y-1))
                    if y+1 < w and grid[x][y+1] == ord('#'):
                        grid[x][y+1] = ord('.')
                        stack.append((x, y+1))

    print(count)

if __name__ == "__main__":
    main()
```