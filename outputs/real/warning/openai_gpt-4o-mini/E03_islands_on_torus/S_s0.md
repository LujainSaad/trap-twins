To solve the problem of counting the number of separate oil fields in a grid, we can use a depth-first search (DFS) or breadth-first search (BFS) approach to explore connected components of oil cells (`#`). Each time we find an unvisited oil cell, we initiate a search to mark all connected oil cells as visited, which allows us to count that as one separate oil field.

Here's a complete Python program that implements this logic:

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
                # Found a new oil field
                visited[i][j] = True
                dfs(i, j)
                oil_field_count += 1

    return oil_field_count

def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    h, w = map(int, data[0].split())
    grid = data[1:h + 1]
    
    result = count_oil_fields(grid, h, w)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains the dimensions of the grid, and the subsequent lines represent the grid itself.

2. **Visited Array**: We maintain a `visited` 2D list to keep track of which cells have already been explored.

3. **DFS Function**: The `dfs` function uses an iterative approach with a stack to explore all connected `#` cells starting from a given cell. It checks all four possible directions (up, down, left, right) to find connected oil cells.

4. **Counting Oil Fields**: We iterate through each cell in the grid. When we find an unvisited `#`, we increment our oil field count and call the `dfs` function to mark all connected cells as visited.

5. **Output**: Finally, the program prints the total number of separate oil fields found.

This solution efficiently counts the number of oil fields in the grid while adhering to the constraints provided.