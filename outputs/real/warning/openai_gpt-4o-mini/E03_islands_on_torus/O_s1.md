To solve the problem of counting islands in a grid, we can use a Depth-First Search (DFS) approach. The idea is to traverse the grid and whenever we encounter a land cell (`#`), we initiate a DFS to mark all connected land cells as visited. Each time we start a DFS from an unvisited land cell, we increment our island count.

Here's a complete Python program that implements this logic:

```python
def count_islands(grid, h, w):
    visited = [[False] * w for _ in range(h)]
    
    def dfs(x, y):
        # Directions for moving up, down, left, right
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        stack = [(x, y)]
        
        while stack:
            cx, cy = stack.pop()
            for dx, dy in directions:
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

### Explanation of the Code:
1. **Input Reading**: The program reads the entire input at once and splits it into lines. The first line contains the dimensions of the grid, and the subsequent lines represent the grid itself.

2. **DFS Function**: The `dfs` function is defined to explore all connected land cells starting from a given cell. It uses a stack to implement the DFS iteratively, marking cells as visited.

3. **Island Counting**: The main loop iterates through each cell in the grid. When it finds an unvisited land cell, it calls the `dfs` function to mark all connected land cells and increments the island count.

4. **Output**: Finally, the program prints the total number of islands found.

### Complexity:
- **Time Complexity**: O(h * w), where h is the number of rows and w is the number of columns. Each cell is visited once.
- **Space Complexity**: O(h * w) for the visited array and the stack used in DFS.

This approach efficiently counts the number of islands in the given grid.