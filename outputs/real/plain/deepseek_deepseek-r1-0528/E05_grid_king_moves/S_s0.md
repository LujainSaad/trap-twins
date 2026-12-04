
To solve this problem, we need to find the shortest path from the top-left corner to the bottom-right corner of a grid where some cells are walls (represented by '#') and others are free (represented by '.'). The robot can move in four directions: up, down, left, or right. The solution involves using Breadth-First Search (BFS) to explore the grid level by level, ensuring the shortest path is found efficiently.

### Approach
1. **Problem Analysis**: The grid is represented as a 2D array where each cell can be either a wall or free. The robot starts at the top-left corner (0,0) and needs to reach the bottom-right corner (h-1, w-1). The movement is restricted to adjacent free cells (up, down, left, right).
2. **Intuition**: BFS is suitable here because it explores all possible paths level by level, ensuring the first time we reach the destination, it is via the shortest path. This is due to BFS's property of visiting nodes in order of their distance from the start.
3. **Algorithm Selection**: We use BFS starting from (0,0). For each cell, we check its four neighbors. If a neighbor is free and unvisited, we mark it with the current step count + 1 and enqueue it. The process continues until we either reach the destination or exhaust all possibilities.
4. **Complexity Analysis**: The algorithm runs in O(h * w) time since each cell is processed at most once. The space complexity is also O(h * w) to store the distance matrix and the queue.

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
    for i in range(1, 1 + h):
        grid.append(data[i].strip())
    
    dist = [[-1] * w for _ in range(h)]
    q = collections.deque()
    
    if grid[0][0] == '.':
        dist[0][0] = 0
        q.append((0, 0))
    
    while q:
        r, c = q.popleft()
        if r == h - 1 and c == w - 1:
            break
        
        for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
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
1. **Reading Input**: The input is read from standard input. The first line contains the grid dimensions (h, w), followed by h lines representing the grid.
2. **Initialization**: A distance matrix `dist` is initialized with -1 (indicating unvisited cells). The queue starts with the initial position (0, 0) if it's free ('.'), setting its distance to 0.
3. **BFS Execution**: The BFS loop processes each cell by checking its four neighbors. If a neighbor is free and unvisited, its distance is updated to the current cell's distance + 1, and it is enqueued.
4. **Termination**: The loop terminates when the destination (h-1, w-1) is dequeued, or the queue is empty. The distance to the destination is printed, which is -1 if unreachable.

This approach efficiently finds the shortest path using BFS, leveraging its property of exploring nodes in order of increasing distance from the start.