Here's a complete Python program that solves the problem of counting islands on a donut-shaped map. The program uses depth-first search (DFS) to explore the land cells and count the distinct islands.

```python
def count_islands(h, w, grid):
    visited = [[False] * w for _ in range(h)]
    
    def dfs(x, y):
        # Mark the current cell as visited
        visited[x][y] = True
        
        # Define the possible movements (up, down, left, right)
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        
        for dx, dy in directions:
            nx, ny = (x + dx) % h, (y + dy) % w  # Wrap around using modulo
            if grid[nx][ny] == '#' and not visited[nx][ny]:
                dfs(nx, ny)

    island_count = 0
    
    for i in range(h):
        for j in range(w):
            if grid[i][j] == '#' and not visited[i][j]:
                # Found an unvisited land cell, start a DFS
                dfs(i, j)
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

2. **DFS Function**: The `dfs` function is defined to explore all connected land cells starting from a given cell. It marks cells as visited and recursively visits neighboring cells.

3. **Island Counting**: The main loop iterates through each cell in the grid. When it finds an unvisited land cell (`#`), it initiates a DFS from that cell, marking all reachable land cells as visited, and increments the island count.

4. **Output**: Finally, the program prints the total number of islands found.

### Usage:
To use this program, you would typically run it in an environment where you can provide input through standard input, such as a terminal or an online coding platform that supports Python. The input format should match the specified format in the problem statement.