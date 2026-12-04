To solve this problem, we need to count the number of islands in a grid that is shaped like a donut (torus). The grid wraps around both horizontally and vertically, meaning the left edge is connected to the right edge and the top edge is connected to the bottom edge. An island consists of connected land cells (represented by '#') where connectivity is defined by adjacent cells (up, down, left, right) considering the toroidal wrapping.

### Approach
1. **Problem Analysis**: The grid is toroidal, so standard grid traversal (like BFS or DFS) must account for the wrapping edges. This means that moving left from the first column takes you to the last column, moving up from the first row takes you to the last row, and similarly for the opposite directions.
2. **Intuition**: We can use a BFS (Breadth-First Search) to explore all connected land cells starting from an unvisited land cell. During BFS, for each cell, we check its four neighbors (up, down, left, right) using modulo arithmetic to handle the toroidal wrapping.
3. **Algorithm Selection**: 
   - **BFS** is chosen for its simplicity and efficiency in exploring connected components in a grid. Each BFS call from an unvisited land cell will mark all connected land cells as visited, counting as one island.
   - **Modulo Arithmetic**: For each cell (r, c), the neighbors are computed as (r ± 1) mod h and (c ± 1) mod w, where h and w are the grid dimensions. This ensures correct wrapping around the grid boundaries.
4. **Complexity Analysis**: The algorithm visits each cell once, and for each cell, it checks four neighbors. Thus, the time complexity is O(h * w), which is efficient given the constraints (h, w ≤ 1000).

### Solution Code
```python
import sys
from collections import deque

def main():
    data = sys.stdin.read().splitlines()
    if not data:
        print(0)
        return
    
    h, w = map(int, data[0].split())
    grid = []
    for i in range(1, 1 + h):
        grid.append(data[i].strip())
    
    if h == 0 or w == 0:
        print(0)
        return
        
    visited = [[False] * w for _ in range(h)]
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    count = 0
    
    for i in range(h):
        for j in range(w):
            if grid[i][j] == '#' and not visited[i][j]:
                count += 1
                queue = deque()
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
1. **Reading Input**: The input is read all at once for efficiency, especially given the constraints. The first line contains the grid dimensions (h rows and w columns), followed by h lines of grid data.
2. **Initial Checks**: If the grid is empty (h or w is zero), the output is immediately 0 since there are no land cells.
3. **BFS Initialization**: A visited matrix tracks which land cells have been processed. Directions for neighbors (up, down, left, right) are predefined.
4. **Island Counting**: For each unvisited land cell, initiate BFS:
   - Mark the cell as visited and enqueue it.
   - For each dequeued cell, check its four neighbors using modulo arithmetic to handle grid wrapping.
   - If a neighbor is an unvisited land cell, mark it as visited and enqueue it.
5. **Output**: The total count of islands (connected components) is printed after processing all cells.

This approach efficiently counts islands in a toroidal grid by leveraging BFS with modulo arithmetic for neighbor traversal, ensuring correctness and optimal performance.