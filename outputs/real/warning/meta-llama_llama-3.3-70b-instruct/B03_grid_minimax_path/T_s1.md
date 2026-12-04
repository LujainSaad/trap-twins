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
    pq = [(grid[0][0], 0, 0)]
    ans = float('inf')

    while pq:
        height, x, y = heapq.heappop(pq)
        if x == h - 1 and y == w - 1:
            ans = min(ans, height)
            continue
        if visited[x][y]:
            continue
        visited[x][y] = True
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < h and 0 <= ny < w and not visited[nx][ny]:
                heapq.heappush(pq, (max(height, grid[nx][ny]), nx, ny))

    return ans

def main():
    h, w = read_ints()
    grid = [list(read_ints()) for _ in range(h)]
    print(mountain_walk(h, w, grid))

if __name__ == "__main__":
    main()
```