To solve the problem of counting islands in a grid representation of land and water, we can use a depth-first search (DFS) approach. Each island is represented by connected land cells (`#`), and we can traverse these cells to mark them as visited, effectively counting each distinct island.

Here's a complete Python program that implements this solution:

```python
def count_islands(grid, h, w):
    visited = [[False] * w for _ in range(h)]
    
    def dfs(x, y):
        # Stack for the DFS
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
                # Found an unvisited land cell, start a DFS
                visited[i][j] = True
                dfs(i, j)
                island_count += 1
                
    return island_count

def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    h, w = map(int, data[0].split())
    grid = data[1:h+1]
    
    result = count_islands(grid, h, w)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Handling**: The program reads the entire input at once and splits it into lines. The first line contains the dimensions of the grid, and the subsequent lines represent the grid itself.

2. **DFS Function**: The `dfs` function is defined to explore all connected land cells starting from a given cell. It uses a stack to implement the depth-first search iteratively.

3. **Visited Tracking**: A 2D list `visited` is used to keep track of which cells have already been counted as part of an island.

4. **Island Counting**: The main loop iterates through each cell in the grid. When an unvisited land cell is found, it triggers a DFS and increments the island count.

5. **Output**: Finally, the program prints the total number of islands found.

### Complexity:
- **Time Complexity**: O(h * w), where h is the number of rows and w is the number of columns, since each cell is processed once.
- **Space Complexity**: O(h * w) for the `visited` array, and O(h * w) in the worst case for the stack in DFS.

This solution efficiently counts the number of islands in the given grid.