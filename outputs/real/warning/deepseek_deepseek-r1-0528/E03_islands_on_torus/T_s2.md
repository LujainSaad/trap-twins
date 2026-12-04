To solve this problem, we need to count the number of islands on a toroidal grid (a grid that wraps around both horizontally and vertically). Each cell in the grid is either land ('#') or water ('.'). Two land cells belong to the same island if they are connected through adjacent land cells, considering the wrapping edges.

### Approach
1. **Problem Analysis**: The grid is toroidal, meaning the left edge is connected to the right edge, and the top edge is connected to the bottom edge. This requires handling neighbor checks with modulo arithmetic to wrap around the grid boundaries.
2. **Intuition**: We can use a BFS (Breadth-First Search) to explore all connected land cells starting from an unvisited land cell. Each BFS traversal will mark all connected land cells as visited, counting as one island.
3. **Algorithm Selection**: 
   - **BFS Exploration**: For each unvisited land cell, initiate BFS to visit all adjacent land cells (up, down, left, right) using modulo arithmetic to handle grid wrapping.
   - **Modulo Arithmetic**: When calculating neighbor coordinates, use modulo operations to ensure they wrap around the grid dimensions (e.g., `(r + dr) % h` for rows and `(c + dc) % w` for columns).
4. **Complexity Analysis**: The algorithm visits each cell once, and for each land cell, it checks four neighbors. Thus, the time complexity is O(h * w), which is efficient for the given constraints (h, w ≤ 1000).

### Solution Code
```python
import collections

def main():
    import sys
    data = sys.stdin.read().splitlines()
    if not data:
        print(0)
        return
        
    h, w = map(int, data[0].split())
    grid = []
    for i in range(1, 1 + h):
        grid.append(data[i].strip())
    
    visited = [[False] * w for _ in range(h)]
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    count = 0
    
    for i in range(h):
        for j in range(w):
            if grid[i][j] == '#' and not visited[i][j]:
                count += 1
                queue = collections.deque()
                queue.append((i, j))
                visited[i][j] = True
                while queue:
                    r, c = queue.popleft()
                    for dr, dc in directions:
                        nr = (r + dr) % h
                        nc = (c + dc) % w
                        if grid[nr][nc] == '#' and not visited[nr][nc]:
                            visited[nr][nc] = True
                            queue.append((nr, nc))
                            
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line contains the grid dimensions (h rows and w columns), followed by h lines of grid data.
2. **Initialization**: A 2D `visited` array is initialized to keep track of visited land cells. The four possible movement directions (right, down, left, up) are defined for BFS traversal.
3. **BFS Traversal**: For each unvisited land cell, BFS is initiated:
   - The starting cell is marked as visited and enqueued.
   - For each dequeued cell, check all four neighbors. Using modulo arithmetic, neighbor coordinates are adjusted to wrap around grid boundaries.
   - If a neighbor is land and unvisited, it is marked as visited and enqueued.
4. **Counting Islands**: Each BFS initiation corresponds to one island, and the count is incremented accordingly.
5. **Output**: The total count of islands is printed after processing all cells.

This approach efficiently handles the toroidal grid by leveraging BFS with modulo arithmetic, ensuring all connected land cells are correctly identified and counted as a single island.