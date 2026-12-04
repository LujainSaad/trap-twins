Here's a complete Python program that solves the problem of counting separate oil fields in a grid representation of a desert. The program uses depth-first search (DFS) to explore and mark connected components of oil cells (`#`).

```python
def count_oil_fields(grid, h, w):
    visited = [[False] * w for _ in range(h)]
    
    def dfs(x, y):
        # Stack for the DFS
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

### Explanation:
1. **Input Handling**: The program reads the entire input at once and splits it into lines. The first line contains the dimensions of the grid, and the subsequent lines represent the grid itself.
  
2. **DFS Function**: The `dfs` function explores all connected `#` cells starting from a given cell. It uses a stack to implement the depth-first search iteratively.

3. **Counting Oil Fields**: The main loop iterates through each cell in the grid. When it finds an unvisited `#`, it increments the oil field count and calls the `dfs` function to mark all connected `#` cells as visited.

4. **Output**: Finally, the program prints the total number of separate oil fields found in the grid.

### Usage:
To run the program, you can provide input through standard input. For example, you can save the input in a text file and run the program while redirecting the input from that file.