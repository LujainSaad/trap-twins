To solve the problem of counting separate oil fields in a grid, we can use a depth-first search (DFS) or breadth-first search (BFS) approach to explore connected components of oil cells (`#`). Each time we find an unvisited oil cell, we can initiate a search to mark all connected oil cells as visited, effectively counting one oil field.

Here's a complete Python program that implements this logic:

```python
def count_oil_fields(h, w, grid):
    visited = [[False] * w for _ in range(h)]
    
    def dfs(x, y):
        # Stack for DFS
        stack = [(x, y)]
        while stack:
            cx, cy = stack.pop()
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:  # Up, Down, Left, Right
                nx, ny = cx + dx, cy + dy
                if 0 <= nx < h and 0 <= ny < w and not visited[nx][ny] and grid[nx][ny] == '#':
                    visited[nx][ny] = True
                    stack.append((nx, ny))

    oil_field_count = 0
    
    for i in range(h):
        for j in range(w):
            if grid[i][j] == '#' and not visited[i][j]:
                # Found an unvisited oil cell, start a DFS
                visited[i][j] = True
                dfs(i, j)
                oil_field_count += 1
    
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

1. **Input Reading**: The program reads the entire input at once and splits it into lines. The first line contains the dimensions of the grid, and the subsequent lines represent the grid itself.

2. **Visited Matrix**: A 2D list `visited` is created to keep track of which cells have been checked.

3. **DFS Function**: The `dfs` function is defined to explore all connected oil cells starting from a given cell. It uses a stack to implement the DFS iteratively.

4. **Counting Oil Fields**: The main loop iterates through each cell in the grid. When it finds an unvisited oil cell, it marks it as visited and calls the `dfs` function to mark all connected oil cells. Each time a new unvisited oil cell is found, the oil field count is incremented.

5. **Output**: Finally, the total count of oil fields is printed.

### Complexity:
- **Time Complexity**: O(h * w), where h is the number of rows and w is the number of columns, since each cell is processed once.
- **Space Complexity**: O(h * w) for the visited matrix and the stack used in DFS.

This solution efficiently counts the number of separate oil fields in the grid based on the provided constraints.