To solve this problem, we need to find the shortest path from the top-left corner to the bottom-right corner of a grid where some cells are blocked by walls. The solution involves using a Breadth-First Search (BFS) algorithm, which efficiently explores all possible paths level by level, ensuring the first time we reach the destination is via the shortest path.

### Approach
1. **Problem Analysis**: The grid consists of free cells ('.') and walls ('#'). The goal is to move from the start (0,0) to the destination (h-1, w-1) using the minimum number of moves, where each move is to an adjacent free cell (up, down, left, right).
2. **Intuition**: BFS is suitable here because it explores all neighboring cells level by level. The first time we reach the destination, the number of moves taken is guaranteed to be the minimum.
3. **Algorithm Selection**: BFS is chosen for its ability to find the shortest path in an unweighted grid. We use a queue to manage the cells to be explored next, starting from the initial position.
4. **Complexity Analysis**: The algorithm visits each cell at most once, leading to a time complexity of O(h * w), which is efficient for the given constraints (h, w ≤ 1000).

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
        
    visited = [[False] * w for _ in range(h)]
    dist = [[-1] * w for _ in range(h)]
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    
    q = deque()
    q.append((0, 0))
    visited[0][0] = True
    dist[0][0] = 0
    
    while q:
        x, y = q.popleft()
        if x == h-1 and y == w-1:
            print(dist[x][y])
            return
            
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < h and 0 <= ny < w:
                if not visited[nx][ny] and grid[nx][ny] == '.':
                    visited[nx][ny] = True
                    dist[nx][ny] = dist[x][y] + 1
                    q.append((nx, ny))
                    
    print(-1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line contains the grid dimensions (h, w), followed by h lines representing the grid.
2. **Initial Checks**: The start and end cells are checked to ensure they are not walls; if either is a wall, the output is immediately -1.
3. **BFS Initialization**: A queue is initialized with the starting position (0, 0). The `visited` matrix tracks visited cells, and the `dist` matrix records the shortest distance from the start to each cell.
4. **BFS Execution**: For each cell dequeued, the algorithm checks its four neighbors. If a neighbor is within bounds, unvisited, and free ('.'), it updates the neighbor's distance and enqueues it.
5. **Termination**: If the destination cell (h-1, w-1) is reached, its distance is printed. If the queue is exhausted without reaching the destination, -1 is printed.

This approach efficiently explores the grid using BFS to find the shortest path or determine unreachability, adhering to the problem constraints.