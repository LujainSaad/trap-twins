To solve this problem, we need to find the minimum number of moves required to navigate from the top-left corner to the bottom-right corner of a grid, where each move can be to any adjacent cell (including diagonally adjacent cells). The grid may contain walls (represented by '#') which cannot be traversed. The solution involves using a Breadth-First Search (BFS) algorithm to explore all possible paths from the start to the end point, leveraging the fact that BFS inherently finds the shortest path in an unweighted grid.

### Approach
1. **Problem Analysis**: The problem involves navigating a grid from the start (top-left) to the end (bottom-right) with moves allowed to any of the 8 neighboring cells (including diagonals). The challenge is to find the shortest path while avoiding walls.
2. **Intuition**: BFS is suitable here because it explores all possible paths level by level, ensuring the first time we reach the destination is via the shortest path. Each move from a cell to its neighbor counts as one step.
3. **Algorithm Selection**: We use BFS starting from the top-left cell. For each cell dequeued, we check all 8 possible neighboring cells. If a neighbor is within bounds, is free ('.'), and hasn't been visited, we mark it as visited, set its distance, and enqueue it.
4. **Complexity Analysis**: The algorithm processes each cell at most once. For a grid of size \(h \times w\), the time complexity is \(O(h \times w \times 8) = O(hw)\), which is efficient for the given constraints (up to \(1000 \times 1000\) grid).

### Solution Code
```python
from collections import deque

def main():
    dirs = [(-1, -1), (-1, 0), (-1, 1),
            (0, -1),           (0, 1),
            (1, -1),  (1, 0),  (1, 1)]
    
    h, w = map(int, input().split())
    grid = [input().strip() for _ in range(h)]
    
    dist = [[-1] * w for _ in range(h)]
    q = deque()
    dist[0][0] = 0
    q.append((0, 0))
    
    ans = -1
    while q:
        i, j = q.popleft()
        if i == h - 1 and j == w - 1:
            ans = dist[i][j]
            break
            
        for dx, dy in dirs:
            ni = i + dx
            nj = j + dy
            if 0 <= ni < h and 0 <= nj < w:
                if grid[ni][nj] == '.' and dist[ni][nj] == -1:
                    dist[ni][nj] = dist[i][j] + 1
                    q.append((ni, nj))
                    
    print(ans)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The directions for all 8 possible moves are predefined. The grid dimensions and the grid itself are read from input.
2. **BFS Setup**: A distance matrix `dist` is initialized to `-1` (indicating unvisited cells). The start cell (0, 0) is set to distance 0 and enqueued.
3. **BFS Execution**: The BFS loop processes each cell in the queue. For each cell, if it is the destination (bottom-right), the distance is recorded, and the loop exits.
4. **Neighbor Processing**: For each cell, all 8 neighbors are checked. Valid neighbors (within bounds, free, and unvisited) have their distances updated and are enqueued.
5. **Output**: After BFS completes, the shortest path distance to the destination is printed if reachable; otherwise, `-1` is printed.

This approach efficiently explores all possible paths using BFS, ensuring the shortest path is found in optimal time for the given problem constraints.