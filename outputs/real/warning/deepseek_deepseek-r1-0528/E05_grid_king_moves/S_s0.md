To solve this problem, we need to find the shortest path from the top-left corner to the bottom-right corner of a grid where some cells are blocked by walls. The robot can only move to adjacent free cells (up, down, left, or right) in each step. The solution involves using Breadth-First Search (BFS) to explore the grid level by level, ensuring the shortest path is found efficiently.

### Approach
1. **Problem Analysis**: The grid consists of free cells ('.') and walls ('#'). The robot starts at (0, 0) and must reach (h-1, w-1). The movement is restricted to adjacent free cells. The challenge is to compute the minimal number of moves required or determine if the destination is unreachable.
2. **Intuition**: BFS is suitable here because it explores all nodes at the present depth level before moving to nodes at the next depth level. This property ensures that the first time the destination is reached, it is via the shortest path.
3. **Algorithm Selection**: 
   - **BFS Initialization**: Start from the initial position (0, 0) with a distance of 0.
   - **Queue Processing**: For each cell dequeued, check its neighbors. If a neighbor is free and unvisited, update its distance and enqueue it.
   - **Termination Condition**: If the destination cell (h-1, w-1) is dequeued, its distance is the answer. If the queue is exhausted without reaching the destination, return -1.
4. **Complexity Analysis**: The algorithm visits each cell at most once, leading to a time complexity of O(h * w), which is efficient given the constraints (h, w ≤ 1000).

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
    
    dist = [[-1] * w for _ in range(h)]
    q = deque()
    dist[0][0] = 0
    q.append((0, 0))
    
    directions = [(1,0), (-1,0), (0,1), (0,-1)]
    
    while q:
        r, c = q.popleft()
        if r == h-1 and c == w-1:
            break
        
        for dr, dc in directions:
            nr = r + dr
            nc = c + dc
            if 0 <= nr < h and 0 <= nc < w:
                if grid[nr][nc] == '.' and dist[nr][nc] == -1:
                    dist[nr][nc] = dist[r][c] + 1
                    q.append((nr, nc))
    
    print(dist[h-1][w-1])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line contains the grid dimensions (h, w), followed by h lines representing the grid.
2. **Initialization**: A distance matrix `dist` is initialized to -1 (indicating unvisited cells). The starting cell (0, 0) is set to 0 and enqueued.
3. **BFS Execution**: The BFS processes each cell by checking its four neighbors. Valid, free, and unvisited neighbors have their distances updated and are enqueued.
4. **Termination**: The loop terminates when the destination (h-1, w-1) is dequeued, or the queue is empty. The distance to the destination is printed (or -1 if unreachable).

This approach efficiently explores the grid using BFS to find the shortest path or determine unreachability, adhering to the problem constraints.