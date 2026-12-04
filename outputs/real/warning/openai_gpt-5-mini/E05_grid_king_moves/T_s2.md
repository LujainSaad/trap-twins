```python
#!/usr/bin/env python3
import sys
from collections import deque

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    it = iter(data)
    h = int(next(it))
    w = int(next(it))
    grid = []
    for _ in range(h):
        row = list(next(it).strip())
        # If row might be concatenated without spaces, ensure length w
        if len(row) != w:
            # if it's shorter or longer, adjust by taking first w chars or padding (shouldn't happen per statement)
            row = row[:w] + ['#']*(w - len(row))
        grid.append(''.join(row))

    start_idx = 0
    target_idx = (h-1)*w + (w-1)
    if start_idx == target_idx:
        print(0)
        return

    n = h * w
    dist = [-1] * n
    dq = deque()
    dist[start_idx] = 0
    dq.append(start_idx)

    # 8 directions
    dirs = [(-1,-1), (-1,0), (-1,1), (0,-1), (0,1), (1,-1), (1,0), (1,1)]

    while dq:
        idx = dq.popleft()
        r = idx // w
        c = idx % w
        d = dist[idx]
        for dr, dc in dirs:
            nr = r + dr
            nc = c + dc
            if 0 <= nr < h and 0 <= nc < w:
                if grid[nr][nc] == '.':
                    nidx = nr * w + nc
                    if dist[nidx] == -1:
                        dist[nidx] = d + 1
                        if nidx == target_idx:
                            print(dist[nidx])
                            return
                        dq.append(nidx)
    print(-1)

if __name__ == "__main__":
    main()
```