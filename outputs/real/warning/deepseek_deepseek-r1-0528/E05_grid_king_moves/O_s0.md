To solve this problem, we need to find the shortest path from the top-left corner to the bottom-right corner of a grid where some cells are blocked by walls. The solution involves using a Breadth-First Search (BFS) algorithm, which efficiently explores all possible paths level by level, ensuring the first time we reach the destination is via the shortest path.

### Approach
1. **Problem Analysis**: The grid consists of free cells (.) and walls (#). The goal is to move from the start (0,0) to the end (h-1, w-1) using the minimum number of moves, where each move is to an adjacent free cell (up, down, left, right). If the end is unreachable, we return -1.
2. **Intuition**: BFS is suitable here because it explores all neighboring cells level by level. The first time we reach the destination, we have the shortest path since BFS processes nodes in order of their distance from the start.
3. **Algorithm Selection**: We use BFS starting from (0,0). For each cell, we check its four neighbors. If a neighbor is free and unvisited, we mark it as visited and record its distance from the start.
4. **Complexity Analysis**: The algorithm visits each cell at most once. With grid dimensions up to 1000x1000, the time complexity is O(h*w), which is efficient for the given constraints.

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
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    
    queue = deque()
    dist[0][0] = 0
    queue.append((0, 0))
    
    while queue:
        x, y = queue.popleft()
        if x == h-1 and y == w-1:
            print(dist[x][y])
            return
            
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < h and 0 <= ny < w:
                if grid[nx][ny] == '.' and dist[nx][ny] == -1:
                    dist[nx][ny] = dist[x][y] + 1
                    queue.append((nx, ny))
                    
    print(-1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The first line contains grid dimensions `h` (rows) and `w` (columns). Subsequent lines form the grid.
2. **Initial Checks**: If the start or end cell is a wall, output -1 immediately.
3. **BFS Initialization**: A distance matrix `dist` is initialized to -1 (unvisited). The start cell (0,0) is set to 0 moves and added to the queue.
4. **BFS Execution**: For each cell dequeued, check its four neighbors. If a neighbor is free and unvisited, update its distance and enqueue it.
5. **Termination**: If the end cell is reached, print its distance. If the queue is exhausted without reaching the end, print -1.

This approach efficiently finds the shortest path using BFS, leveraging its property of exploring nodes in order of increasing distance from the start. The solution handles all edge cases, including unreachable destinations.