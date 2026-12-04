To solve this problem, we need to find the minimum number of moves required to navigate from the top-left corner to the bottom-right corner of a grid-based maze. The maze consists of free cells ('.') and walls ('#'), and movement is restricted to adjacent free cells (up, down, left, right). The solution involves using Breadth-First Search (BFS) to explore the grid efficiently, ensuring the shortest path is found due to BFS's property of exploring all nodes level by level.

### Approach
1. **Problem Analysis**: The maze is represented as a grid where each cell is either free ('.') or a wall ('#'). The goal is to move from the top-left cell (0,0) to the bottom-right cell (h-1, w-1) using the fewest moves, where each move transitions to an adjacent free cell.
2. **Intuition**: BFS is suitable here because it explores all nodes at the present depth level before moving to nodes at the next depth level. This ensures that the first time we reach the destination, we have taken the shortest path.
3. **Algorithm Selection**: 
   - **BFS Initialization**: Start from the top-left cell (0,0) with a distance of 0.
   - **Queue Management**: Use a queue to manage the cells to be explored. For each cell dequeued, check its four adjacent cells. If an adjacent cell is free and unvisited, enqueue it with an incremented distance.
   - **Termination Condition**: If the destination cell (h-1, w-1) is dequeued, its distance is the answer. If the queue is exhausted without reaching the destination, return -1.
4. **Complexity Analysis**: The algorithm processes each cell at most once, leading to a time complexity of O(h*w), which is efficient for the given constraints (h, w ≤ 1000).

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
    
    dist = [[-1] * w for _ in range(h)]
    directions = [(1,0), (-1,0), (0,1), (0,-1)]
    queue = collections.deque()
    dist[0][0] = 0
    queue.append((0,0))
    
    while queue:
        x, y = queue.popleft()
        if x == h-1 and y == w-1:
            break
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < h and 0 <= ny < w:
                if grid[nx][ny] == '.' and dist[nx][ny] == -1:
                    dist[nx][ny] = dist[x][y] + 1
                    queue.append((nx, ny))
    
    print(dist[h-1][w-1])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line contains the grid dimensions (h, w), followed by h lines describing the grid.
2. **Initialization**: A distance matrix `dist` is initialized to -1 (indicating unvisited cells), except for the starting cell (0,0) which is set to 0. A queue is initialized with the starting cell.
3. **BFS Execution**: The queue processes each cell by checking its four neighbors. Valid, free, and unvisited neighbors are enqueued with their distance updated to the current cell's distance + 1.
4. **Termination Check**: If the destination cell (h-1, w-1) is dequeued, the loop breaks, and the distance to this cell is printed. If the queue is exhausted without reaching the destination, -1 is printed, indicating no path exists.

This approach efficiently explores the grid using BFS to find the shortest path or determine unreachability, adhering to the problem constraints and requirements.