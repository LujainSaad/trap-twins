To solve the problem of counting islands on a toroidal grid (where the edges wrap around), we can use a depth-first search (DFS) approach. The key steps involve reading the grid, traversing it to find connected components of land cells (`#`), and ensuring that we correctly handle the wrapping behavior of the grid.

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
            nr = (r + dr) % h  # Wrap around vertically
            nc = (c + dc) % w  # Wrap around horizontally
            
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

2. **Visited Tracking**: A 2D list `visited` is created to keep track of which cells have already been counted as part of an island.

3. **Depth-First Search (DFS)**: The `dfs` function is defined to explore all connected land cells starting from a given cell. It marks cells as visited and recursively visits all adjacent land cells, taking care to wrap around the edges of the grid using the modulo operator.

4. **Island Counting**: The main loop iterates through each cell in the grid. When it finds an unvisited land cell, it initiates a DFS from that cell, which marks all connected land cells as visited. Each time a new DFS is initiated, it indicates the discovery of a new island.

5. **Output**: Finally, the total count of islands is printed.

This solution efficiently counts the islands in a grid of size up to 1000x1000, adhering to the constraints provided.