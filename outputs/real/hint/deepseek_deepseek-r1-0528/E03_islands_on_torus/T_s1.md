
To solve this problem, we need to count the number of islands on a grid that wraps around both horizontally and vertically, forming a torus (donut-shaped surface). Each cell in the grid is either land ('#') or water ('.'). Two land cells belong to the same island if they are connected through adjacent land cells, considering the wrapping edges.

### Approach
1. **Problem Analysis**: The grid wraps around its edges, meaning the left edge is connected to the right edge, and the top edge is connected to the bottom edge. This requires special handling when checking adjacent cells during traversal.
2. **Graph Traversal**: We use a BFS (Breadth-First Search) approach to explore each connected land mass (island). For each unvisited land cell, we initiate BFS to mark all connected land cells as visited.
3. **Handling Wrapping Edges**: During BFS, when checking adjacent cells, we use modulo arithmetic to handle the wrapping. For a cell at (r, c), its neighbors are (r ± 1 mod h, c) and (r, c ± 1 mod w).
4. **Complexity Analysis**: The algorithm processes each cell once during the BFS traversal. The time complexity is O(h * w) since each cell is visited at most once, and each cell's neighbors are checked in constant time. The space complexity is O(h * w) for storing the visited matrix.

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
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    count = 0

    for i in range(h):
        for j in range(w):
            if grid[i][j] == '#' and not visited[i][j]:
                count += 1
                q = deque()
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

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line contains the grid dimensions (h rows and w columns), followed by h lines of grid data.
2. **Initialization**: A visited matrix is initialized to keep track of visited land cells. The directions list defines the four possible adjacent moves (up, down, left, right).
3. **BFS Traversal**: For each unvisited land cell, BFS is initiated. During BFS, each cell's neighbors are checked using modulo arithmetic to handle grid wrapping. If a neighbor is land and unvisited, it is marked as visited and added to the queue.
4. **Counting Islands**: Each BFS initiation corresponds to discovering a new island, hence the count is incremented. The final count of islands is printed after processing all cells.

This approach efficiently handles the grid wrapping by using modulo arithmetic during neighbor checks, ensuring all connected land cells are correctly identified as part of the same island. The BFS ensures optimal traversal of each island, and the visited matrix prevents reprocessing of cells.