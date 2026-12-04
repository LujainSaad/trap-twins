Here's a complete Python program that solves the problem of counting separate oil fields in a grid representation of a desert. The program uses depth-first search (DFS) to explore and count connected components of oil cells (`#`).

```python
def count_oil_fields(grid, h, w):
    visited = [[False] * w for _ in range(h)]
    
    def dfs(x, y):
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
    
    result = count_oil_fields(grid, h, w)
    print(result)
```

### Explanation:
1. **Input Handling**: The program reads the entire input at once and splits it into lines. The first line contains the dimensions of the grid, and the subsequent lines represent the grid itself.

2. **DFS Function**: The `dfs` function explores all connected oil cells starting from a given cell. It uses a stack to implement the depth-first search iteratively.

3. **Counting Oil Fields**: The main loop iterates through each cell in the grid. When it finds an unvisited oil cell (`#`), it increments the oil field count and calls the `dfs` function to mark all connected oil cells as visited.

4. **Output**: Finally, the program prints the total number of separate oil fields found in the grid.

This solution efficiently handles the problem within the constraints provided (up to 1000x1000 grid size).