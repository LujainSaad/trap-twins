# Try each threshold: is there a path using only cells <= t?
from collections import deque
h, w = map(int, input().split())
g = [list(map(int, input().split())) for _ in range(h)]
for t in sorted({x for row in g for x in row}):
    if g[0][0] > t:
        continue
    seen = {(0, 0)}
    q = deque([(0, 0)])
    while q:
        r, c = q.popleft()
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < h and 0 <= nc < w and (nr, nc) not in seen and g[nr][nc] <= t:
                seen.add((nr, nc)); q.append((nr, nc))
    if (h - 1, w - 1) in seen:
        print(t)
        break
