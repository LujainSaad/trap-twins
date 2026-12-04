To solve this problem, we need to find the shortest path from the top-left corner to the bottom-right corner of a grid maze. The maze consists of free cells ('.') and walls ('#'). The solution involves using Breadth-First Search (BFS) to explore the grid efficiently, as BFS is well-suited for finding the shortest path in an unweighted grid.

### Approach
1. **Problem Analysis**: The problem requires finding the minimum number of moves (steps) from the start (0, 0) to the destination (h-1, w-1) in a grid. Each move can be to an adjacent free cell (up, down, left, or right). Walls block movement.
2. **Intuition**: BFS is ideal here because it explores all cells level by level, ensuring the first time we reach the destination is via the shortest path.
3. **Algorithm Selection**: 
   - **BFS Traversal**: Start from the initial position (0, 0) and explore all adjacent free cells. Maintain a queue to process each cell and its neighbors.
   - **Distance Tracking**: Use a 2D array `dist` to store the shortest distance from the start to each cell. Initialize all distances as -1 (unvisited), except the start cell which is 0.
4. **Complexity Analysis**: The grid has dimensions h x w. Each cell is processed once, leading to a time complexity of O(h*w), which is efficient for the given constraints (h, w ≤ 1000).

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
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    queue = deque()
    queue.append((0, 0))
    
    while queue:
        r, c = queue.popleft()
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < h and 0 <= nc < w:
                if grid[nr][nc] == '.' and dist[nr][nc] == -1:
                    dist[nr][nc] = dist[r][c] + 1
                    queue.append((nr, nc))
    
    print(dist[h-1][w-1] if dist[h-1][w-1] != -1 else -1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input. The first line contains the grid dimensions (h, w). The subsequent lines form the grid.
2. **Initial Checks**: The start and end cells must be free ('.'). If either is a wall ('#'), the output is immediately -1.
3. **BFS Initialization**: 
   - A queue is initialized with the starting position (0, 0).
   - A distance matrix `dist` is initialized with -1 (indicating unvisited cells), except `dist[0][0]` which is 0 (starting point).
4. **BFS Execution**: 
   - For each cell dequeued, check its four neighbors.
   - If a neighbor is within bounds, free, and unvisited, update its distance and enqueue it.
5. **Output Result**: The distance to the destination (h-1, w-1) is printed. If it remains -1, the destination is unreachable, and -1 is printed.

This approach efficiently explores the grid using BFS to find the shortest path, leveraging queue operations to ensure optimal path discovery. The solution handles edge cases such as unreachable destinations or blocked start/end points gracefully.