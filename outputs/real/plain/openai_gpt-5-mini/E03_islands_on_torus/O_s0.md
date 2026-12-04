```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    it = iter(data)
    try:
        h = int(next(it))
        w = int(next(it))
    except StopIteration:
        return
    rows = []
    for _ in range(h):
        try:
            s = next(it)
        except StopIteration:
            s = ''
        # If the token may be shorter (unlikely), pad by reading characters from subsequent tokens
        if len(s) < w:
            # join more tokens until length >= w
            parts = [s]
            while len(''.join(parts)) < w:
                try:
                    parts.append(next(it))
                except StopIteration:
                    break
            s = ''.join(parts)
        rows.append(s)

    grid = [bytearray(row, 'ascii') for row in rows]

    cnt = 0
    for i in range(h):
        row = grid[i]
        for j in range(w):
            if row[j] == ord('#'):
                cnt += 1
                # BFS/DFS to mark component
                stack = [(i, j)]
                row[j] = ord('.')  # mark visited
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
    print(cnt)

if __name__ == "__main__":
    main()
```