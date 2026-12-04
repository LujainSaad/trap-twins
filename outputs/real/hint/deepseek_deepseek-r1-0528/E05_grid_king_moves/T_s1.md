To solve this problem, we need to find the minimum number of moves required to navigate from the top-left corner to the bottom-right corner of a grid, where each move can be to any adjacent cell (including diagonally adjacent cells). The grid may contain walls (denoted by '#') that cannot be traversed, and the solution should return -1 if the destination is unreachable.

### Approach
1. **Problem Analysis**: The problem involves navigating a grid from the start (0,0) to the end (h-1, w-1) using the least number of moves. Each move can be to any of the 8 neighboring cells (horizontal, vertical, or diagonal), provided the target cell is free ('.') and within grid bounds. The challenge is to efficiently compute the shortest path in terms of moves.

2. **Intuition**: The problem resembles a shortest path problem in an unweighted grid, making Breadth-First Search (BFS) the optimal choice. BFS naturally explores all nodes level by level, ensuring the first time we reach the destination, we have the minimal number of moves.

3. **Algorithm Selection**: 
   - **BFS**: We start BFS from the top-left cell, exploring all 8 possible neighbors. For each valid neighbor (within bounds and free), we update its distance and enqueue it. The process continues until we either reach the destination or exhaust all possibilities.
   - **Early Termination**: To optimize, we terminate BFS as soon as we reach the destination, leveraging BFS's property that the first encounter guarantees the shortest path.

4. **Complexity Analysis**: 
   - **Time Complexity**: O(h * w), as each cell is processed at most once. With 8 neighbors per cell, the total operations are 8 * h * w, which is O(h * w) for large grids (h, w ≤ 1000).
   - **Space Complexity**: O(h * w) for storing the distance grid and queue, which is feasible given the constraints.

### Solution Code
```python
import collections

def main():
    import sys
    data = sys.stdin.read().splitlines()
    if not data:
        return
    
    h, w = map(int, data[0].split())
    grid = []
    for i in range(1, 1+h):
        grid.append(list(data[i].strip()))
    
    if h == 1 and w == 1:
        print(0)
        return
        
    dirs = [(dx, dy) for dx in (-1,0,1) for dy in (-1,0,1) if dx != 0 or dy != 0]
    dist = [[-1] * w for _ in range(h)]
    q = collections.deque()
    dist[0][0] = 0
    q.append((0,0))
    
    while q:
        x, y = q.popleft()
        for dx, dy in dirs:
            nx = x + dx
            ny = y + dy
            if 0 <= nx < h and 0 <= ny < w:
                if grid[nx][ny] == '.' and dist[nx][ny] == -1:
                    if nx == h-1 and ny == w-1:
                        print(dist[x][y] + 1)
                        return
                    dist[nx][ny] = dist[x][y] + 1
                    q.append((nx, ny))
                    
    print(-1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line contains grid dimensions (h, w), followed by h lines representing the grid.
2. **Special Case Handling**: If the grid is 1x1, the output is 0 since the start and end are the same.
3. **BFS Initialization**: 
   - **Directions**: All 8 possible move directions (horizontal, vertical, diagonal) are defined.
   - **Distance Grid**: Initialized to -1 (unvisited), with the start cell (0,0) set to 0.
   - **Queue**: Initialized with the start cell for BFS traversal.
4. **BFS Execution**: 
   - For each dequeued cell, explore all 8 neighbors. If a neighbor is valid (within bounds, free, and unvisited), update its distance and enqueue it.
   - If the neighbor is the destination, print the incremented distance (current cell's distance + 1) and exit immediately.
5. **Output Result**: If the destination is unreachable, print -1 after BFS completes without finding the destination.

This approach efficiently navigates the grid using BFS, ensuring optimal performance and correctness for the given problem constraints.