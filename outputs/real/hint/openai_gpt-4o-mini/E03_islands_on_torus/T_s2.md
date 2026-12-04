Here's a complete Python program that solves the problem of counting islands on a toroidal grid (donut-shaped map). The program uses depth-first search (DFS) to explore the land cells and count the distinct islands.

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
                # Found an unvisited land cell, start a new DFS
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

### Explanation:
1. **Input Handling**: The program reads the entire input at once and splits it into lines. The first line contains the dimensions of the grid, and the subsequent lines represent the grid itself.

2. **DFS Function**: The `dfs` function is defined to explore all connected land cells starting from a given cell. It marks cells as visited and recursively visits neighboring cells.

3. **Island Counting**: The main loop iterates through each cell in the grid. When it finds an unvisited land cell (`#`), it triggers a DFS to mark all connected land cells and increments the island count.

4. **Toroidal Wrapping**: The modulo operation ensures that when moving up, down, left, or right, the indices wrap around the grid, simulating the donut shape.

5. **Output**: Finally, the program prints the total number of islands found.

This program efficiently counts the islands in a grid of size up to 1000x1000, adhering to the problem constraints.