To solve this problem, we need to count the number of islands in a grid that is wrapped around both horizontally and vertically (like a donut). Each cell in the grid is either land ('#') or water ('.'). Two land cells belong to the same island if they are connected through adjacent land cells, considering the wrap-around edges.

### Approach
1. **Problem Analysis**: The grid is toroidal, meaning the left edge is connected to the right edge, and the top edge is connected to the bottom edge. This requires special handling when checking adjacent cells during traversal.
2. **Intuition**: We can use a BFS (Breadth-First Search) to explore each connected component of land cells. For each unvisited land cell, we initiate BFS to mark all connected land cells as visited, counting each connected component as one island.
3. **Algorithm Selection**: BFS is suitable here because it efficiently explores all connected land cells in the grid. The BFS accounts for the toroidal nature by using modulo arithmetic to handle wrap-around edges when calculating neighbor coordinates.
4. **Complexity Analysis**: The algorithm visits each cell once, and for each land cell, it checks four neighbors. Thus, the time complexity is O(h * w), where h and w are the grid dimensions. The space complexity is O(h * w) for the visited matrix and the BFS queue.

### Solution Code
```python
from collections import deque
import sys

def main():
    data = sys.stdin.read().splitlines()
    if not data:
        print(0)
        return
        
    h, w = map(int, data[0].split())
    grid = []
    for i in range(1, 1+h):
        grid.append(data[i].strip())
    
    if h == 0 or w == 0:
        print(0)
        return
        
    visited = [[False] * w for _ in range(h)]
    dr = [-1, 1, 0, 0]
    dc = [0, 0, -1, 1]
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
                    for d in range(4):
                        nr = (r + dr[d]) % h
                        nc = (c + dc[d]) % w
                        if grid[nr][nc] == '#' and not visited[nr][nc]:
                            visited[nr][nc] = True
                            q.append((nr, nc))
                            
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line contains the grid dimensions (h rows and w columns), followed by h lines of grid data.
2. **Initialization**: A visited matrix is initialized to keep track of visited land cells. Directions for adjacent cells (up, down, left, right) are defined using displacement vectors.
3. **BFS Traversal**: For each unvisited land cell, BFS is initiated. The BFS explores all connected land cells by checking four possible neighbors (using modulo arithmetic to handle wrap-around edges). Each visited cell is marked to avoid reprocessing.
4. **Counting Islands**: Each BFS initiation corresponds to discovering a new island, so the count is incremented each time BFS starts from an unvisited land cell.
5. **Output**: The total count of islands is printed after processing all cells.

This approach efficiently handles the toroidal grid by leveraging BFS with modulo arithmetic, ensuring accurate island counting while adhering to the problem constraints.