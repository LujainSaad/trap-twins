Here's a complete Python 3 program that solves the problem of counting islands in a grid. The program uses depth-first search (DFS) to explore the land cells and count distinct islands.

```python
def count_islands(grid, h, w):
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

    island_count = 0
    for i in range(h):
        for j in range(w):
            if grid[i][j] == '#' and not visited[i][j]:
                # Found an unvisited land cell, start a new DFS
                visited[i][j] = True
                dfs(i, j)
                island_count += 1

    return island_count

def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    h, w = map(int, data[0].split())
    grid = data[1:h + 1]
    
    result = count_islands(grid, h, w)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation:
1. **Input Handling**: The program reads the entire input at once and splits it into lines. The first line contains the dimensions of the grid, and the subsequent lines represent the grid itself.

2. **DFS Function**: The `dfs` function is defined to explore all connected land cells starting from a given cell. It uses a stack to implement the depth-first search iteratively.

3. **Counting Islands**: The main logic iterates through each cell in the grid. When it finds an unvisited land cell (`#`), it increments the island count and calls the `dfs` function to mark all connected land cells as visited.

4. **Output**: Finally, the program prints the total number of islands found.

### Usage:
To run the program, you can provide input through standard input. For example, you can save the input in a file and run the program using redirection, or you can run it in an interactive environment where you can paste the input directly.