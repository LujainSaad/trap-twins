To solve the problem of finding the minimum possible cost of a walk on a grid, where the cost is defined as the maximum height encountered along the path from the top-left cell to the bottom-right cell, we can utilize a binary search combined with a breadth-first search (BFS) approach.

Here's a step-by-step breakdown of the solution:

1. **Binary Search**: We will perform a binary search on the possible maximum heights (costs) from the minimum height in the grid to the maximum height in the grid. The goal is to find the smallest maximum height that allows a valid path from the top-left to the bottom-right.

2. **BFS for Pathfinding**: For each candidate maximum height during the binary search, we will use BFS to determine if there exists a path from the start to the end cell that only traverses cells with heights less than or equal to the candidate height.

3. **Grid Traversal**: We will traverse the grid using BFS, starting from the top-left corner and attempting to reach the bottom-right corner while respecting the height constraint.

Here is the complete Python program implementing this approach:

```python
from collections import deque

def can_reach_end(grid, h, w, max_height):
    if grid[0][0] > max_height or grid[h-1][w-1] > max_height:
        return False
    
    directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    queue = deque([(0, 0)])
    visited = [[False] * w for _ in range(h)]
    visited[0][0] = True
    
    while queue:
        x, y = queue.popleft()
        
        if x == h - 1 and y == w - 1:
            return True
        
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < h and 0 <= ny < w and not visited[nx][ny] and grid[nx][ny] <= max_height:
                visited[nx][ny] = True
                queue.append((nx, ny))
    
    return False

def minimum_cost(grid, h, w):
    low, high = min(min(row) for row in grid), max(max(row) for row in grid)
    
    while low < high:
        mid = (low + high) // 2
        if can_reach_end(grid, h, w, mid):
            high = mid
        else:
            low = mid + 1
            
    return low

def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    h, w = map(int, data[0].split())
    grid = [list(map(int, line.split())) for line in data[1:h+1]]
    
    result = minimum_cost(grid, h, w)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- **can_reach_end**: This function checks if it's possible to reach the bottom-right corner of the grid from the top-left corner without stepping on cells that exceed the `max_height` using BFS.
- **minimum_cost**: This function implements the binary search over the possible heights to find the minimum maximum height that allows a valid path.
- **main**: This function handles input and output. It reads the grid dimensions and the grid itself, then calls `minimum_cost` to compute and print the result.

### Complexity:
- The time complexity is O(h * w * log(max_height)), where `log(max_height)` comes from the binary search over the heights and `O(h * w)` is the complexity of the BFS for each height check. Given the constraints, this approach is efficient and feasible.