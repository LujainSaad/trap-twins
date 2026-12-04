```python
import sys
import heapq

def read_ints():
    return map(int, sys.stdin.readline().split())

def read_int():
    return int(sys.stdin.readline())

def mountain_walk(h, w, grid):
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    visited = [[False for _ in range(w)] for _ in range(h)]

    def is_valid(x, y):
        return 0 <= x < h and 0 <= y < w and not visited[x][y]

    def get_neighbors(x, y, max_height):
        neighbors = []
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if is_valid(nx, ny) and grid[nx][ny] <= max_height:
                neighbors.append((nx, ny))
        return neighbors

    queue = [(grid[0][0], 0, 0)]
    min_cost = float('inf')

    while queue:
        height, x, y = heapq.heappop(queue)
        min_cost = min(min_cost, height)
        if x == h - 1 and y == w - 1:
            break
        visited[x][y] = True
        for nx, ny in get_neighbors(x, y, height):
            heapq.heappush(queue, (max(height, grid[nx][ny]), nx, ny))

    return min_cost

def main():
    h, w = read_ints()
    grid = [list(read_ints()) for _ in range(h)]
    print(mountain_walk(h, w, grid))

if __name__ == "__main__":
    main()
```