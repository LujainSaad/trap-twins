To solve the problem of counting islands on a toroidal grid, we can use a depth-first search (DFS) approach. The key points to consider are:

1. **Grid Representation**: The grid is represented as a list of strings, where `#` indicates land and `.` indicates water.
2. **Toroidal Nature**: The grid wraps around both horizontally and vertically, meaning that moving off one edge of the grid brings you back on the opposite edge.
3. **Island Definition**: An island is defined as a connected component of `#` cells, where connectivity is defined by adjacent cells (up, down, left, right).

The algorithm will involve:
- Iterating through each cell in the grid.
- When a `#` cell is found that hasn't been visited, we initiate a DFS to mark all connected `#` cells as visited.
- Each time we initiate a DFS from an unvisited `#`, we increment our island count.

Here's the complete Python program implementing this logic:

```python
def count_islands(h, w, grid):
    visited = [[False] * w for _ in range(h)]
    
    def dfs(r, c):
        # Mark the current cell as visited
        visited[r][c] = True
        # Directions for moving in the grid (up, down, left, right)
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        
        for dr, dc in directions:
            nr = (r + dr) % h  # Wrap around vertically
            nc = (c + dc) % w  # Wrap around horizontally
            if grid[nr][nc] == '#' and not visited[nr][nc]:
                dfs(nr, nc)
    
    island_count = 0
    
    for r in range(h):
        for c in range(w):
            if grid[r][c] == '#' and not visited[r][c]:
                # Found an unvisited land cell, start a new DFS
                dfs(r, c)
                island_count += 1
    
    return island_count

# Read input
import sys
input = sys.stdin.read
data = input().splitlines()

h, w = map(int, data[0].split())
grid = data[1:h + 1]

# Count islands and print the result
result = count_islands(h, w, grid)
print(result)
```

### Explanation of the Code:
1. **Input Handling**: We read all input at once and split it into lines. The first line contains the dimensions of the grid, and the subsequent lines represent the grid itself.
2. **Visited Tracking**: We maintain a `visited` matrix to keep track of which cells have already been counted as part of an island.
3. **DFS Function**: The `dfs` function explores all connected land cells recursively, marking them as visited.
4. **Island Counting**: We iterate through each cell in the grid. When we find an unvisited land cell, we call `dfs` and increment our island count.
5. **Output**: Finally, we print the total number of islands found.

This approach efficiently counts the islands while respecting the toroidal nature of the grid, ensuring that we correctly handle edge cases where cells wrap around.