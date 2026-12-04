```python
import sys
import heapq

def min_cost(grid):
    rows, cols = len(grid), len(grid[0])
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    queue = [(grid[0][0], 0, 0)]
    visited = {(0, 0): grid[0][0]}

    while queue:
        cost, row, col = heapq.heappop(queue)
        if row == rows - 1 and col == cols - 1:
            return cost

        for dr, dc in directions:
            nr, nc = row + dr, col + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                new_cost = cost + grid[nr][nc]
                if (nr, nc) not in visited or new_cost < visited[(nr, nc)]:
                    visited[(nr, nc)] = new_cost
                    heapq.heappush(queue, (new_cost, nr, nc))

def main():
    rows, cols = map(int, input().split())
    grid = [list(map(int, input().split())) for _ in range(rows)]
    print(min_cost(grid))

if __name__ == "__main__":
    main()
```