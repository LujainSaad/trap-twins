To solve the problem of counting separate oil fields in a grid representation of a desert, we can use a depth-first search (DFS) or breadth-first search (BFS) approach to explore connected components of oil cells (`#`). Each time we find an unvisited oil cell, we can initiate a search to mark all connected oil cells as visited, thereby counting one oil field.

Here's a complete Python program that implements this logic:

```python
def count_oil_fields(h, w, grid):
    visited = [[False] * w for _ in range(h)]
    
    def dfs(x, y):
        # Stack for DFS
        stack = [(x, y)]
        while stack:
            cx, cy = stack.pop()
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nx, ny = cx + dx, cy + dy
                if 0 <= nx < h and 0 <= ny < w and not visited[nx][ny] and grid[nx][ny] == '#':
                    visited[nx][ny] = True
                    stack.append((nx, ny))
    
    oil_field_count = 0
    
    for i in range(h):
        for j in range(w):
            if grid[i][j] == '#' and not visited[i][j]:
                # Found a new oil field
                visited[i][j] = True
                oil_field_count += 1
                dfs(i, j)
    
    return oil_field_count

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    h, w = map(int, data[0].split())
    grid = data[1:h + 1]
    
    result = count_oil_fields(h, w, grid)
    print(result)
```

### Explanation of the Code:

1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains the dimensions of the grid, and the subsequent lines represent the grid itself.

2. **Visited Tracking**: A 2D list `visited` is initialized to keep track of which cells have been checked.

3. **Depth-First Search (DFS)**: The `dfs` function explores all connected `#` cells starting from a given cell. It uses a stack to implement the DFS iteratively.

4. **Counting Oil Fields**: The main loop iterates through each cell in the grid. When it finds an unvisited `#`, it increments the oil field count and calls `dfs` to mark all connected `#` cells as visited.

5. **Output**: Finally, the program prints the total count of oil fields.

### Complexity:
- **Time Complexity**: O(h * w), where h is the number of rows and w is the number of columns, since each cell is processed at most once.
- **Space Complexity**: O(h * w) for the `visited` array and the stack used in DFS.

This solution efficiently counts the number of separate oil fields in the grid as required by the problem statement.