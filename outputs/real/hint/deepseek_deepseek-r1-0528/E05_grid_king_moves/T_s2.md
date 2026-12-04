To solve this problem, we need to find the minimum number of moves required to navigate from the top-left corner to the bottom-right corner of a grid, where each move can be to any adjacent cell (including diagonally adjacent cells). The grid may contain walls that block movement, and we need to handle cases where the destination is unreachable.

### Approach
1. **Problem Analysis**: The problem involves navigating a grid from the start (0,0) to the end (h-1, w-1) using moves in all 8 possible directions (including diagonals). The grid contains free cells ('.') and walls ('#'), and we can only move to free cells. The challenge is to find the shortest path in terms of the number of moves.
2. **Intuition**: Since each move has a uniform cost (1 move per step), Breadth-First Search (BFS) is suitable because it naturally explores all nodes level by level, ensuring the first time we reach the destination is via the shortest path.
3. **Algorithm Selection**: We use BFS starting from the initial position (0,0). For each cell, we explore all 8 neighboring cells. If a neighbor is free and unvisited, we mark it as visited, record the step count (parent's steps + 1), and enqueue it. If we reach the destination during this exploration, we immediately return the step count. If the queue is exhausted without reaching the destination, we return -1.
4. **Optimization**: Early termination is implemented; as soon as the destination is reached during BFS traversal, the step count is returned immediately, avoiding unnecessary processing.
5. **Complexity Analysis**: The time complexity is O(h * w) since each cell is processed at most once. The space complexity is also O(h * w) for the visited matrix and the queue.

### Solution Code
```python
import sys
from collections import deque

def main():
    data = sys.stdin.read().splitlines()
    if not data:
        print(-1)
        return
    
    try:
        h, w = map(int, data[0].split())
    except:
        print(-1)
        return
        
    grid = []
    for i in range(1, 1 + h):
        grid.append(data[i].strip())
    
    if h == 1 and w == 1:
        print(0)
        return
        
    visited = [[False] * w for _ in range(h)]
    q = deque()
    visited[0][0] = True
    q.append((0, 0, 0))
    
    while q:
        r, c, steps = q.popleft()
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue
                nr = r + dr
                nc = c + dc
                if 0 <= nr < h and 0 <= nc < w:
                    if not visited[nr][nc] and grid[nr][nc] == '.':
                        if nr == h - 1 and nc == w - 1:
                            print(steps + 1)
                            return
                        visited[nr][nc] = True
                        q.append((nr, nc, steps + 1))
                        
    print(-1)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line contains the grid dimensions (h, w), followed by h lines describing the grid.
2. **Initial Checks**: If the grid is a single cell (1x1), the output is 0 since no moves are needed.
3. **BFS Initialization**: A queue is initialized with the starting position (0, 0) and step count 0. A visited matrix tracks visited cells to avoid reprocessing.
4. **BFS Execution**: For each cell dequeued, all 8 neighboring cells are checked. Valid, unvisited free cells are enqueued with an incremented step count. If the destination cell (h-1, w-1) is encountered, the current step count + 1 is printed, and the program exits.
5. **Termination**: If the queue is exhausted without reaching the destination, -1 is printed, indicating the destination is unreachable.

This approach efficiently explores the grid using BFS, ensuring optimal pathfinding with minimal moves and handling unreachable cases gracefully.