```python
import sys
import heapq

def read_ints():
    return map(int, sys.stdin.readline().split())

def read_int():
    return int(sys.stdin.readline())

def read_string():
    return sys.stdin.readline().strip()

def solve():
    h, w = read_ints()
    grid = [list(read_ints()) for _ in range(h)]

    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    queue = [(grid[0][0], 0, 0)]
    visited = {(0, 0): grid[0][0]}

    while queue:
        cost, x, y = heapq.heappop(queue)

        if x == h - 1 and y == w - 1:
            print(cost)
            return

        for dx, dy in directions:
            nx, ny = x + dx, y + dy

            if 0 <= nx < h and 0 <= ny < w:
                new_cost = cost + grid[nx][ny]

                if (nx, ny) not in visited or new_cost < visited[(nx, ny)]:
                    visited[(nx, ny)] = new_cost
                    heapq.heappush(queue, (new_cost, nx, ny))

if __name__ == "__main__":
    solve()
```