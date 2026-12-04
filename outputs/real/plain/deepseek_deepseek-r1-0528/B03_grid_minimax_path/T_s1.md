To solve this problem, we need to find the minimum possible cost of a path from the top-left cell to the bottom-right cell in a grid, where the cost is defined as the maximum height encountered along the path. The solution involves using binary search combined with a BFS to efficiently determine the smallest maximum height that allows a valid path.

### Approach
1. **Binary Search Setup**: The solution starts by determining the range for binary search. The lower bound (`low`) is set to the maximum of the heights of the start and end cells, as any valid path must include these cells. The upper bound (`high`) is set to the maximum height in the entire grid, as this guarantees a path exists.
2. **Binary Search Execution**: For each midpoint value (`mid`) in the current search range, the algorithm checks if there exists a path from the start to the end where all cells on the path have heights ≤ `mid`.
3. **BFS Path Check**: The BFS function verifies the existence of such a path. It starts from the top-left cell, exploring adjacent cells (up, down, left, right) that meet the height constraint (≤ `mid`). If the bottom-right cell is reached, the function returns `True`; otherwise, it returns `False`.
4. **Adjusting Search Range**: Based on the BFS result, the search range is adjusted. If a valid path exists (`check(mid)` returns `True`), the upper bound is set to `mid`; otherwise, the lower bound is set to `mid + 1`.
5. **Termination**: The binary search terminates when `low` equals `high`, which is the minimum cost path.

### Solution Code
```python
import collections

def main():
    h, w = map(int, input().split())
    grid = [list(map(int, input().split())) for _ in range(h)]
    
    low = max(grid[0][0], grid[h-1][w-1])
    high = max(max(row) for row in grid)
    
    dirs = [(1,0), (-1,0), (0,1), (0,-1)]
    
    def check(mid):
        if grid[0][0] > mid or grid[h-1][w-1] > mid:
            return False
        visited = [[False] * w for _ in range(h)]
        queue = collections.deque()
        visited[0][0] = True
        queue.append((0, 0))
        while queue:
            r, c = queue.popleft()
            if r == h-1 and c == w-1:
                return True
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < h and 0 <= nc < w and not visited[nr][nc] and grid[nr][nc] <= mid:
                    visited[nr][nc] = True
                    queue.append((nr, nc))
        return False
    
    while low < high:
        mid = (low + high) // 2
        if check(mid):
            high = mid
        else:
            low = mid + 1
            
    print(low)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The grid dimensions and heights are read from standard input.
2. **Initial Setup**: The initial `low` value is set to the maximum of the start and end cell heights, ensuring any valid path must at least cover these heights. The `high` value is the maximum height in the grid, guaranteeing a path exists.
3. **BFS Function (`check`)**: This function checks if a path exists from the start to the end where all cells on the path have heights ≤ `mid`. It uses a queue for BFS and a visited matrix to track explored cells.
4. **Binary Search**: The binary search narrows down the minimum cost by adjusting `low` and `high` based on whether a valid path exists for the current midpoint (`mid`). If a path exists, `high` is reduced to `mid`; otherwise, `low` is increased to `mid + 1`.
5. **Output Result**: The loop exits when `low` equals `high`, which is printed as the minimum cost path.

This approach efficiently narrows down the solution space using binary search and verifies path existence with BFS, ensuring optimal performance even for large grids.