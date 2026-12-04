```python
import sys
import heapq

def read_ints():
    return map(int, sys.stdin.readline().split())

def read_int():
    return int(sys.stdin.readline())

def solve():
    h, w = read_ints()
    g = [list(read_ints()) for _ in range(h)]

    def is_valid_path(path):
        max_height = 0
        for r, c in path:
            max_height = max(max_height, g[r][c])
        return max_height

    def get_neighbors(r, c):
        neighbors = []
        if r > 0:
            neighbors.append((r - 1, c))
        if r < h - 1:
            neighbors.append((r + 1, c))
        if c > 0:
            neighbors.append((r, c - 1))
        if c < w - 1:
            neighbors.append((r, c + 1))
        return neighbors

    min_cost = float('inf')
    queue = [(g[0][0], [(0, 0)])]
    visited = set()
    while queue:
        cost, path = heapq.heappop(queue)
        r, c = path[-1]
        if (r, c) == (h - 1, w - 1):
            min_cost = min(min_cost, cost)
        if (r, c) in visited:
            continue
        visited.add((r, c))
        for neighbor in get_neighbors(r, c):
            new_path = path + [neighbor]
            new_cost = max(cost, g[neighbor[0]][neighbor[1]])
            heapq.heappush(queue, (new_cost, new_path))

    print(min_cost)

if __name__ == '__main__':
    solve()
```