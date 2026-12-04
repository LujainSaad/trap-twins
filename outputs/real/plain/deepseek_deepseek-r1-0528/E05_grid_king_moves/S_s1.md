
To solve this problem, we need to find the shortest path from the top-left corner to the bottom-right corner of a grid where some cells are walls. The robot can only move to adjacent free cells (up, down, left, right). The solution involves using Breadth-First Search (BFS) to explore all possible paths level by level, ensuring the shortest path is found efficiently.

### Approach
1. **Problem Analysis**: The grid consists of free cells (.) and walls (#). The robot starts at (0,0) and must reach (h-1, w-1). The movement is restricted to adjacent free cells.
2. **Intuition**: BFS is suitable here because it explores all possible paths level by level, ensuring the first time we reach the destination is via the shortest path.
3. **Algorithm Selection**: 
   - **BFS**: We use a queue to process each cell, exploring its neighbors. Each step increments the move count, and the first time we reach the destination, we return the move count.
   - **Visited Tracking**: A 2D array `dist` keeps track of the minimum moves required to reach each cell and marks visited cells to avoid reprocessing.
4. **Complexity Analysis**: The algorithm processes each cell at most once, leading to a time complexity of O(h*w), which is efficient for the given constraints (h, w ≤ 1000).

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
    for i in range(1, 1+h):
        grid.append(data[i].strip())
    
    if grid[0][0] == '#' or grid[h-1][w-1] == '#':
        print(-1)
        return
        
    dist = [[-1] * w for _ in range(h)]
    dist[0][0] = 0
    q = deque()
    q.append((0, 0))
    
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    
    while q:
        x, y = q.popleft()
        if x == h-1 and y == w-1:
            print(dist[x][y])
            return
            
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < h and 0 <= ny < w:
                if grid[nx][ny] == '.' and dist[nx][ny] == -1:
                    dist[nx][ny] = dist[x][y] + 1
                    q.append((nx, ny))
                    
    print(-1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line contains grid dimensions (h, w), followed by h lines describing the grid.
2. **Initial Checks**: The start and end cells are checked for accessibility (they must be free cells).
3. **BFS Initialization**: 
   - A queue is initialized with the starting position (0, 0).
   - A distance matrix `dist` is used to store the move count for each cell, initialized to -1 (unvisited). The start cell is set to 0 moves.
4. **Processing Queue**: 
   - For each cell dequeued, check if it's the destination. If yes, print the move count and exit.
   - Otherwise, explore all four adjacent cells. If a neighbor is free and unvisited, update its distance and enqueue it.
5. **Termination**: If the queue is exhausted without reaching the destination, print -1.

This approach efficiently explores the grid using BFS, ensuring the shortest path is found if it exists. The solution handles edge cases such as walls blocking the path or inaccessible start/end cells.