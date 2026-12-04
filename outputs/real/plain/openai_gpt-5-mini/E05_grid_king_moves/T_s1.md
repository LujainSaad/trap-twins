```python
#!/usr/bin/env python3
import sys
from collections import deque
from array import array

def main():
    data = sys.stdin.buffer.read().splitlines()
    if not data:
        return
    first = data[0].strip().split()
    h = int(first[0]); w = int(first[1])
    grid = [line.decode().rstrip('\n') for line in data[1:1+h]]
    # BFS on 8-neighbors
    n = h * w
    dist = array('i', [-1]) * n
    def idx(r, c): return r * w + c
    dq = deque()
    dist[0] = 0
    dq.append((0, 0))
    # neighbors offsets
    neigh = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]
    target_idx = idx(h-1, w-1)
    # quick check if start==target
    if h == 1 and w == 1:
        print(0)
        return
    while dq:
        r, c = dq.popleft()
        dcur = dist[idx(r,c)]
        for dr, dc in neigh:
            nr = r + dr; nc = c + dc
            if 0 <= nr < h and 0 <= nc < w:
                if grid[nr][nc] == '.':
                    ni = idx(nr, nc)
                    if dist[ni] == -1:
                        dist[ni] = dcur + 1
                        if ni == target_idx:
                            print(dist[ni])
                            return
                        dq.append((nr, nc))
    # finished search
    print(dist[target_idx])

if __name__ == "__main__":
    main()
```