# Trap: flood fill that does not wrap around the edges.
import sys
data = sys.stdin.read().split()
h, w = int(data[0]), int(data[1])
g = data[2:2 + h]
seen = [[False] * w for _ in range(h)]
count = 0
for r in range(h):
    for c in range(w):
        if g[r][c] == "#" and not seen[r][c]:
            count += 1
            seen[r][c] = True
            stack = [(r, c)]
            while stack:
                y, x = stack.pop()
                for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                    if 0 <= ny < h and 0 <= nx < w and g[ny][nx] == "#" and not seen[ny][nx]:
                        seen[ny][nx] = True
                        stack.append((ny, nx))
print(count)
