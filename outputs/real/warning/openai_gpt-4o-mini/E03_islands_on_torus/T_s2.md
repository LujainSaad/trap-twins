To solve the problem of counting the number of islands on a toroidal grid, we can use a depth-first search (DFS) approach. The grid wraps around both horizontally and vertically, which means that when we reach the edges of the grid, we need to consider the opposite edge as well.

Here's a complete Python program that implements this solution:

```python
def count_islands(h, w, grid):
    visited = [[False] * w for _ in range(h)]
    
    def dfs(r, c):
        # Mark the current cell as visited
        visited[r][c] = True
        
        # Directions for moving in the grid (up, down, left, right)
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        
        for dr, dc in directions:
            nr, nc = (r + dr) % h, (c + dc) % w  # Wrap around using modulo
            if grid[nr][nc] == '#' and not visited[nr][nc]:
                dfs(nr, nc)
    
    island_count = 0
    
    for r in range(h):
        for c in range(w):
            if grid[r][c] == '#' and not visited[r][c]:
                # Found an unvisited land cell, start a DFS
                dfs(r, c)
                island_count += 1
    
    return island_count

def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    h, w = map(int, data[0].split())
    grid = data[1:h + 1]
    
    result = count_islands(h, w, grid)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Handling**: The program reads the entire input at once and splits it into lines. The first line contains the dimensions of the grid, and the subsequent lines represent the grid itself.

2. **DFS Function**: The `dfs` function is defined to explore all connected land cells starting from a given cell. It marks cells as visited and recursively visits all adjacent land cells.

3. **Grid Traversal**: The main part of the program iterates through each cell in the grid. When it finds an unvisited land cell (`#`), it calls the `dfs` function to mark all connected land cells as visited and increments the island count.

4. **Toroidal Wrapping**: The modulo operation (`%`) is used to wrap around the grid when moving in any direction. This ensures that if we go off one edge of the grid, we come back on the opposite edge.

5. **Output**: Finally, the total number of islands is printed.

This program efficiently counts the number of islands in a toroidal grid while adhering to the constraints provided.