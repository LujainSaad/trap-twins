To solve this problem, we need to find the shortest path for a robot to deliver a package from the top-left corner to the bottom-right corner of a grid, avoiding walls. The robot can move to adjacent free cells (up, down, left, right) in each move. The solution involves using Breadth-First Search (BFS) to efficiently explore the grid and find the shortest path.

### Approach
1. **Problem Analysis**: The grid consists of free cells (.) and walls (#). The robot starts at (0,0) and must reach (h-1, w-1). The challenge is to find the minimum number of moves (steps) required, or return -1 if the destination is unreachable.
2. **Intuition**: BFS is suitable here because it explores all neighboring cells level by level, ensuring the first time we reach the destination is via the shortest path.
3. **Algorithm Selection**: BFS is chosen for its ability to find the shortest path in an unweighted grid. We maintain a queue to process each cell and a visited matrix to track visited cells and their distances from the start.
4. **Complexity Analysis**: The algorithm processes each cell at most once, leading to a time complexity of O(h * w), which is efficient for the given constraints (h, w ≤ 1000).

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
        
    visited = [[False] * w for _ in range(h)]
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    
    q = deque()
    q.append((0, 0, 0))
    visited[0][0] = True
    
    while q:
        r, c, moves = q.popleft()
        if r == h-1 and c == w-1:
            print(moves)
            return
            
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < h and 0 <= nc < w:
                if not visited[nr][nc] and grid[nr][nc] == '.':
                    visited[nr][nc] = True
                    q.append((nr, nc, moves+1))
                    
    print(-1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line contains the grid dimensions (h, w), followed by h lines describing the grid.
2. **Initial Checks**: The start (0,0) and end (h-1, w-1) cells are checked for walls; if either is a wall, the output is -1 immediately.
3. **BFS Initialization**: A queue is initialized with the starting position (0,0) and initial move count 0. A visited matrix tracks visited cells to avoid reprocessing.
4. **Processing Cells**: For each cell dequeued, if it's the destination, the current move count is printed. Otherwise, adjacent cells are checked. Valid, unvisited free cells are enqueued with an incremented move count.
5. **Termination**: If the queue is exhausted without reaching the destination, -1 is printed, indicating no path exists.

This approach efficiently explores the grid using BFS, ensuring the shortest path is found if it exists. The solution handles edge cases, such as walls at start or end, and large grids within feasible time complexity.