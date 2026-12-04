To solve this problem, we need to find the shortest path for a robot to deliver a package from the top-left corner to the bottom-right corner of a grid, avoiding walls. The robot can move to adjacent free cells (up, down, left, right) in each step. The solution involves using Breadth-First Search (BFS) to explore the grid level by level, ensuring the shortest path is found efficiently.

### Approach
1. **Problem Analysis**: The grid consists of free cells (.) and walls (#). The robot starts at (0, 0) and must reach (h-1, w-1). The challenge is to compute the minimum number of moves required, or return -1 if the destination is unreachable.
2. **Intuition**: BFS is suitable here because it explores all neighboring cells level by level, ensuring the first time we reach the destination is via the shortest path.
3. **Algorithm Selection**: 
   - **Initialization**: Read grid dimensions and the grid itself. Initialize a distance matrix with -1 (indicating unvisited cells) and set the starting cell's distance to 0.
   - **BFS Traversal**: Use a queue to process each cell. For each cell, check its four neighbors. If a neighbor is free and unvisited, update its distance and enqueue it.
   - **Termination Condition**: If the destination cell is dequeued, break out of the loop early as BFS guarantees the shortest path upon first visit.
4. **Complexity Analysis**: The algorithm processes each cell at most once. With grid dimensions up to 1000x1000, the time complexity is O(h*w), which is efficient for the given constraints.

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
    
    if grid[0][0] == '#' or grid[h-1][w-1] == '#':
        print(-1)
        return
        
    dist = [[-1] * w for _ in range(h)]
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    q = collections.deque()
    dist[0][0] = 0
    q.append((0, 0))
    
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

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line contains grid dimensions (h, w), followed by h lines describing the grid.
2. **Initial Checks**: The start and end cells are checked to ensure they are free (not walls). If either is a wall, the output is immediately -1.
3. **BFS Setup**: A distance matrix initialized to -1 tracks the shortest path distances. The starting cell (0, 0) is set to 0 and enqueued.
4. **BFS Execution**: The queue processes each cell, exploring its neighbors. Valid, unvisited free cells have their distances updated and are enqueued.
5. **Termination**: The loop breaks early if the destination cell (h-1, w-1) is dequeued, ensuring efficiency. The distance to the destination is printed, or -1 if it remains unvisited after BFS completes.

This approach efficiently navigates the grid using BFS to find the shortest path while handling edge cases like unreachable destinations or invalid start/end positions.