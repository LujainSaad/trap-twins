Here's a complete Python program that solves the problem of counting islands on a toroidal grid. The program uses depth-first search (DFS) to explore the land cells and count the number of distinct islands.

```python
def count_islands(h, w, grid):
    visited = [[False] * w for _ in range(h)]
    
    def dfs(r, c):
        # Mark the current cell as visited
        visited[r][c] = True
        
        # Define the directions for moving up, down, left, right
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        
        for dr, dc in directions:
            nr, nc = (r + dr) % h, (c + dc) % w  # Wrap around using modulo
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

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    h, w = map(int, data[0].split())
    grid = data[1:h + 1]
    
    result = count_islands(h, w, grid)
    print(result)
```

### Explanation:
1. **Input Handling**: The program reads the entire input at once and splits it into lines. The first line contains the dimensions of the grid, and the subsequent lines represent the grid itself.

2. **DFS Function**: The `dfs` function is defined to explore all connected land cells starting from a given cell. It marks cells as visited and recursively visits all adjacent land cells, taking into account the toroidal nature of the grid using modulo operations.

3. **Counting Islands**: The main loop iterates through each cell in the grid. When it finds an unvisited land cell (`#`), it calls the `dfs` function to mark all connected land cells as visited and increments the island count.

4. **Output**: Finally, the program prints the total number of islands found.

### Usage:
To run the program, provide the input in the specified format, and it will output the number of islands. The program efficiently handles the constraints given (up to 1000x1000 grid size).