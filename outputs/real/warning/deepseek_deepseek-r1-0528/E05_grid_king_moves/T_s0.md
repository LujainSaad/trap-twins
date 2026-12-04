To solve this problem, we need to find the minimum number of moves required to navigate from the top-left corner to the bottom-right corner of a grid, where each move can be to any adjacent cell (including diagonally adjacent cells). The grid may contain walls (represented by '#') that block movement, but diagonal moves are allowed even if the adjacent cells (horizontally or vertically) are walls, as long as the target cell is free ('.').

### Approach
1. **Problem Analysis**: The problem is a classic shortest path problem in an unweighted grid where movements are allowed in all 8 possible directions (up, down, left, right, and the four diagonals). The challenge is to find the shortest path from the start (0,0) to the end (h-1, w-1) avoiding walls.
2. **Intuition**: Breadth-First Search (BFS) is suitable here because it explores all possible paths level by level, ensuring the first time we reach the destination, it is via the shortest path.
3. **Algorithm Selection**: We use BFS starting from the top-left cell. For each cell, we explore all 8 neighboring cells. If a neighbor is within bounds, is free ('.'), and hasn't been visited, we update its distance and enqueue it.
4. **Complexity Analysis**: The grid has dimensions h x w, leading to O(h*w) cells. Each cell is processed once, and for each cell, we check 8 neighbors. Thus, the time complexity is O(h*w*8) = O(h*w), which is efficient for the given constraints (h, w ≤ 1000).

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
    
    if h == 0 or w == 0:
        print(-1)
        return
        
    dirs = [(dx, dy) for dx in (-1,0,1) for dy in (-1,0,1) if (dx, dy) != (0,0)]
    dist = [[-1] * w for _ in range(h)]
    q = collections.deque()
    dist[0][0] = 0
    q.append((0, 0))
    
    ans = -1
    while q:
        x, y = q.popleft()
        if x == h-1 and y == w-1:
            ans = dist[x][y]
            break
            
        for dx, dy in dirs:
            nx, ny = x + dx, y + dy
            if 0 <= nx < h and 0 <= ny < w:
                if grid[nx][ny] == '.' and dist[nx][ny] == -1:
                    dist[nx][ny] = dist[x][y] + 1
                    q.append((nx, ny))
                    
    print(ans)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line contains the grid dimensions (h, w), followed by h lines describing the grid.
2. **Initialization**: We initialize a queue for BFS and a distance matrix `dist` with `-1` (indicating unvisited cells). The starting cell (0,0) is set to distance 0 and enqueued.
3. **BFS Execution**: The BFS processes each cell by exploring all 8 neighboring cells. For each valid (within bounds and free) neighbor not yet visited, its distance is updated, and it is enqueued.
4. **Termination Check**: If the destination cell (h-1, w-1) is reached during BFS, its distance is recorded as the answer. If the queue is exhausted without reaching the destination, the answer remains `-1`.
5. **Output**: The answer (minimum moves or `-1` if unreachable) is printed.

This approach efficiently explores all possible paths using BFS, ensuring the shortest path is found if it exists. The solution handles edge cases, such as 1x1 grids and unreachable destinations, gracefully.