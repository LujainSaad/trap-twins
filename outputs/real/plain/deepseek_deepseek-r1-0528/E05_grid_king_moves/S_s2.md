To solve this problem, we need to find the shortest path for a robot to deliver a package from the top-left corner to the bottom-right corner of a grid, avoiding walls. The grid consists of free cells (.) and walls (#), and the robot can move to adjacent free cells (up, down, left, right) in each step. The solution involves using Breadth-First Search (BFS) to explore the grid level by level, ensuring the shortest path is found efficiently.

### Approach
1. **Problem Analysis**: The problem is modeled as an unweighted grid where each move from one free cell to an adjacent free cell has a cost of 1. The goal is to find the minimum number of moves (shortest path) from the start (0, 0) to the destination (h-1, w-1). BFS is suitable here because it explores all nodes at the present depth level before moving on to nodes at the next depth level, guaranteeing the shortest path in an unweighted graph.

2. **Algorithm Selection**: BFS is chosen for its efficiency in finding the shortest path in unweighted grids. We use a queue to manage the cells to be explored next and a distance matrix to keep track of the minimum moves required to reach each cell from the start.

3. **Complexity Analysis**: The grid has dimensions h x w, and each cell is processed at most once. Thus, the time complexity is O(h * w), which is efficient for the given constraints (h, w ≤ 1000).

4. **Implementation Details**:
   - **Initialization**: Read grid dimensions and the grid itself. Initialize a distance matrix with -1 (unvisited) and set the start cell's distance to 0.
   - **BFS Setup**: Use a queue starting from the top-left cell (0, 0).
   - **BFS Execution**: For each cell dequeued, check its four neighbors. If a neighbor is within bounds, is a free cell, and hasn't been visited, update its distance and enqueue it.
   - **Termination**: If the destination cell is reached, print its distance and exit. If the queue is exhausted without reaching the destination, print -1.

### Solution Code
```python
from collections import deque

def main():
    import sys
    data = sys.stdin.read().splitlines()
    if not data:
        print(-1)
        return
    
    h, w = map(int, data[0].split())
    grid = []
    for i in range(1, 1 + h):
        grid.append(data[i].strip())
    
    if grid[0][0] == '#' or grid[h-1][w-1] == '#':
        print(-1)
        return
        
    dist = [[-1] * w for _ in range(h)]
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    q = deque()
    dist[0][0] = 0
    q.append((0, 0))
    
    while q:
        r, c = q.popleft()
        if r == h - 1 and c == w - 1:
            print(dist[r][c])
            return
            
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < h and 0 <= nc < w:
                if grid[nr][nc] == '.' and dist[nr][nc] == -1:
                    dist[nr][nc] = dist[r][c] + 1
                    q.append((nr, nc))
                    
    print(-1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first line contains the grid dimensions (h, w), followed by h lines describing the grid.
2. **Initial Checks**: The start and end cells are checked to ensure they are not walls. If either is a wall, the output is immediately -1.
3. **BFS Initialization**: A distance matrix is initialized to -1 (indicating unvisited cells), except for the start cell (0, 0) which is set to 0. The BFS queue starts with the start cell.
4. **BFS Execution**: The queue processes each cell, exploring its four neighbors. Valid, unvisited free cells are enqueued with an updated distance.
5. **Termination**: If the destination cell (h-1, w-1) is reached during BFS, its distance is printed. If the queue is exhausted without reaching the destination, -1 is printed, indicating no path exists.

This approach efficiently explores the grid using BFS to find the shortest path while handling edge cases such as unreachable destinations or blocked start/end cells.