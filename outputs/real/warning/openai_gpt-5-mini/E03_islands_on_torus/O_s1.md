```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().splitlines()
    if not data:
        return
    h_w = data[0].split()
    h = int(h_w[0]); w = int(h_w[1])
    grid = [bytearray(data[i+1]) for i in range(h)]

    ans = 0
    for i in range(h):
        row = grid[i]
        for j in range(w):
            if row[j] == 35:  # ord('#') == 35
                ans += 1
                # iterative DFS
                stack = [(i, j)]
                row[j] = 46  # mark visited as '.'
                while stack:
                    r, c = stack.pop()
                    # neighbors: up, down, left, right
                    nr = r - 1
                    if nr >= 0 and grid[nr][c] == 35:
                        grid[nr][c] = 46
                        stack.append((nr, c))
                    nr = r + 1
                    if nr < h and grid[nr][c] == 35:
                        grid[nr][c] = 46
                        stack.append((nr, c))
                    nc = c - 1
                    if nc >= 0 and grid[r][nc] == 35:
                        grid[r][nc] = 46
                        stack.append((r, nc))
                    nc = c + 1
                    if nc < w and grid[r][nc] == 35:
                        grid[r][nc] = 46
                        stack.append((r, nc))
    print(ans)

if __name__ == "__main__":
    main()
```