To solve this problem, we need to find the minimum number of moves required to navigate from the top-left corner to the bottom-right corner of a grid, where each move can be to any adjacent cell (including diagonally adjacent cells). The grid may contain walls that block movement, and we can only move to free cells (denoted by '.'). The solution involves using a Breadth-First Search (BFS) algorithm to explore the grid efficiently, as BFS naturally finds the shortest path in an unweighted grid.

### Approach
1. **Problem Analysis**: The problem involves navigating a grid from the start (0,0) to the destination (h-1, w-1) with moves allowed in all 8 possible directions (including diagonals). The challenge is to find the shortest path or determine if the destination is unreachable.
2. **Intuition**: BFS is suitable here because it explores all possible paths level by level, ensuring the first time we reach the destination, it is via the shortest path. Each move from a cell to its adjacent free cell increments the move count by 1.
3. **Algorithm Selection**: We use BFS starting from the initial position (0, 0). For each cell processed, we check all 8 neighboring cells. If a neighbor is free and unvisited, we mark it as visited and enqueue it with an incremented distance.
4. **Termination Condition**: The BFS terminates when the destination cell is dequeued, at which point the recorded distance is the answer. If the queue is exhausted without reaching the destination, we return -1.
5. **Complexity Analysis**: The algorithm processes each cell at most once. For a grid of size h x w, the time complexity is O(h * w), which is efficient given the constraints (h, w ≤ 1000).

### Solution Code
```python
import collections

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
    
    directions = [(dx, dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if (dx, dy) != (0, 0)]
    
    visited = [[False] * w for _ in range(h)]
    q = collections.deque()
    visited[0][0] = True
    q.append((0, 0, 0))
    
    while q:
        x, y, d = q.popleft()
        if x == h-1 and y == w-1:
            print(d)
            return
            
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < h and 0 <= ny < w:
                if grid[nx][ny] == '.' and not visited[nx][ny]:
                    visited[nx][ny] = True
                    q.append((nx, ny, d+1))
                    
    print(-1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line contains the grid dimensions (h, w), followed by h lines describing the grid.
2. **Initialization**: The BFS starts from (0, 0) with an initial distance of 0. The directions list includes all 8 possible moves (horizontal, vertical, and diagonal).
3. **BFS Execution**: For each cell dequeued, if it is the destination, the distance is printed. Otherwise, all valid adjacent cells (within bounds, free, and unvisited) are enqueued with an incremented distance.
4. **Termination**: If the destination is reached, the distance is printed immediately. If the queue is exhausted without reaching the destination, -1 is printed, indicating no path exists.

This approach efficiently explores the grid using BFS to find the shortest path or determine unreachability, adhering to the problem constraints and requirements.