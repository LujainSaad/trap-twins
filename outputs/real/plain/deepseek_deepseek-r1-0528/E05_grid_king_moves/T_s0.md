
To solve this problem, we need to find the minimum number of moves required to navigate from the top-left corner to the bottom-right corner of a grid, where each move can be to any adjacent cell (including diagonally adjacent cells). The grid may contain walls (denoted by '#') that cannot be traversed, and the solution should return -1 if the destination is unreachable.

### Approach
1. **Problem Analysis**: The problem involves navigating a grid from the start (0,0) to the end (h-1, w-1) with moves allowed in all 8 possible directions (including diagonals). The challenge is to compute the shortest path in terms of the number of moves, considering that walls block movement.
2. **Intuition**: The problem can be modeled as an unweighted graph where each cell is a node connected to its 8 neighbors. The shortest path in such a graph can be efficiently found using Breadth-First Search (BFS), which explores all nodes level by level, ensuring the first time we reach the destination, we have the shortest path.
3. **Algorithm Selection**: BFS is chosen because it naturally explores all possible paths level by level, making it ideal for finding the shortest path in an unweighted grid. Each move from a cell to its neighbor increments the move count by 1.
4. **Optimization**: The BFS algorithm is optimized by:
   - Using a queue to manage the nodes to be explored.
   - Maintaining a distance matrix to track the shortest path to each cell and avoid revisiting cells.
   - Early termination when the destination cell is first reached, as BFS guarantees the shortest path upon first encounter.
5. **Complexity Analysis**: The algorithm runs in O(h * w) time and space, where h and w are the grid dimensions. Each cell is processed at most once, and each processing involves checking 8 neighbors.

### Solution Code
```python
import sys
from collections import deque

def main():
    data = sys.stdin.read().splitlines()
    if not data:
        print(-1)
        return
    
    h, w = map(int, data[0].split())
    grid = []
    for i in range(1, 1 + h):
        grid.append(data[i].strip())
    
    if h == 1 and w == 1:
        print(0)
        return
        
    dist = [[-1] * w for _ in range(h)]
    q = deque()
    dist[0][0] = 0
    q.append((0, 0))
    
    dx = [-1, -1, -1, 0, 0, 1, 1, 1]
    dy = [-1, 0, 1, -1, 1, -1, 0, 1]
    
    while q:
        x, y = q.popleft()
        for i in range(8):
            nx = x + dx[i]
            ny = y + dy[i]
            if nx < 0 or nx >= h or ny < 0 or ny >= w:
                continue
            if grid[nx][ny] != '.' or dist[nx][ny] != -1:
                continue
            dist[nx][ny] = dist[x][y] + 1
            if nx == h - 1 and ny == w - 1:
                print(dist[nx][ny])
                return
            q.append((nx, ny))
            
    print(-1)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first line contains the grid dimensions (h, w), followed by h lines describing the grid.
2. **Initial Checks**: If the grid is a single cell (1x1), the output is 0 since no moves are needed.
3. **BFS Initialization**: A distance matrix `dist` is initialized to -1 (indicating unvisited cells). The starting cell (0,0) is set to 0 and added to the queue.
4. **BFS Execution**: The queue processes each cell, exploring all 8 neighboring cells. Valid moves are within grid bounds, not walls, and unvisited. The distance to each valid neighbor is updated, and if the destination is reached, the distance is printed, and the program exits.
5. **Termination**: If the queue is exhausted without reaching the destination, -1 is printed, indicating no path exists.

This approach efficiently computes the shortest path using BFS, leveraging early termination upon reaching the destination and optimal exploration of grid cells.