To solve this problem, we need to count the number of islands in a grid that wraps around both horizontally and vertically, forming a torus (donut shape). Each cell in the grid is either land ('#') or water ('.'). Two land cells belong to the same island if they are connected through adjacent land cells, considering the wrapping edges.

### Approach
1. **Problem Analysis**: The grid is toroidal, meaning the top edge is connected to the bottom edge, and the left edge is connected to the right edge. This requires special handling when checking adjacent cells during traversal.
2. **Intuition**: We can use a BFS (Breadth-First Search) or DFS (Depth-First Search) to explore connected land cells. The key difference from a standard grid problem is that adjacent cells must be computed using modulo arithmetic to handle the wrapping edges.
3. **Algorithm Selection**: BFS is chosen for its efficiency in exploring all connected land cells starting from an unvisited land cell. For each unvisited land cell encountered, we initiate a BFS to mark all connected land cells as visited, counting each such BFS initiation as one island.
4. **Complexity Analysis**: The algorithm processes each cell once during the BFS traversal. With the grid size up to 1000x1000, the time complexity is O(h*w), which is efficient for the given constraints.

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
    for i in range(1, 1+h):
        grid.append(data[i].strip())
    
    visited = [[False] * w for _ in range(h)]
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    count = 0
    
    for i in range(h):
        for j in range(w):
            if grid[i][j] == '#' and not visited[i][j]:
                count += 1
                q = collections.deque()
                q.append((i, j))
                visited[i][j] = True
                while q:
                    r, c = q.popleft()
                    for dr, dc in directions:
                        nr = (r + dr) % h
                        nc = (c + dc) % w
                        if grid[nr][nc] == '#' and not visited[nr][nc]:
                            visited[nr][nc] = True
                            q.append((nr, nc))
    
    print(count)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line contains the grid dimensions (height `h` and width `w`), followed by `h` lines of grid data.
2. **Initialization**: A `visited` matrix of size `h x w` is initialized to keep track of visited land cells. The four possible movement directions (up, down, left, right) are defined for BFS traversal.
3. **BFS Traversal**: For each unvisited land cell, BFS is initiated:
   - The current cell is marked as visited.
   - For each adjacent cell (computed using modulo arithmetic to handle wrapping), if it's land and unvisited, it's added to the queue for further exploration.
4. **Counting Islands**: Each BFS initiation corresponds to one island, and the count is incremented accordingly.
5. **Output**: The total count of islands is printed after processing all cells.

This approach efficiently handles the toroidal grid by leveraging modulo arithmetic during neighbor checks in BFS, ensuring all connected land cells are correctly identified and counted as a single island.