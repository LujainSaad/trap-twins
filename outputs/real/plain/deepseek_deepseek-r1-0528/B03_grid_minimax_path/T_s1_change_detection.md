This problem is known as the "Swim in Rising Water" problem, which is also found on LeetCode (Problem 778). The problem involves finding a path from the top-left to the bottom-right of a grid where the cost is defined as the maximum height encountered along the path, and the goal is to minimize this cost.

### Differences from the Well-Known Problem:
1. **Grid Dimensions**: The well-known problem typically uses a square grid (n x n), whereas this problem allows rectangular grids (h x w).
2. **Constraints**: The well-known problem on LeetCode has constraints (n ≤ 50), but here the grid can be up to 500x500, requiring more efficient solutions.
3. **Input Handling**: The input format here specifies the grid dimensions first, followed by the grid data, which is similar but not identical to some versions of the problem.

### Solution Approach
The solution uses binary search to determine the minimum possible cost (maximum height along the path). The binary search operates between the lower bound (the maximum of the start and end cell heights) and the upper bound (the maximum height in the grid). For each midpoint value during the search, a BFS checks if a valid path exists where all cells on the path have heights ≤ the midpoint. If a path exists, the upper bound is reduced; otherwise, the lower bound is increased. The process continues until the minimum valid cost is found.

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
1. **Reading Input**: The grid dimensions (h, w) and the grid data are read from standard input.
2. **Binary Search Setup**: The lower bound (`low`) is initialized to the maximum of the start and end cell heights, ensuring any valid path must cover these heights. The upper bound (`high`) is set to the maximum height in the grid.
3. **BFS Path Check**: For each midpoint (`mid`) during the binary search, the `check` function uses BFS to verify if a path exists from the start to the end where all cells have heights ≤ `mid`. The BFS explores adjacent cells (up, down, left, right) that meet the height constraint.
4. **Binary Search Execution**: If a valid path exists for the current `mid`, the upper bound is set to `mid`; otherwise, the lower bound is increased to `mid + 1`. This narrows down the search space until the minimum valid cost (`low`) is found.
5. **Output Result**: The loop exits when `low` equals `high`, which is printed as the minimum cost path.

This approach efficiently narrows down the solution space using binary search and verifies path existence with BFS, ensuring optimal performance for large grids.