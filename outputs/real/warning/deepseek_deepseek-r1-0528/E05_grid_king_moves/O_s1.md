To solve this problem, we need to find the shortest path from the top-left corner to the bottom-right corner of a grid maze where some cells are blocked by walls. The solution involves using Breadth-First Search (BFS) to efficiently explore all possible paths from the starting point to the destination, ensuring the shortest path is found.

### Approach
1. **Problem Analysis**: The maze is represented as a grid with free cells ('.') and walls ('#'). The goal is to navigate from the top-left (0,0) to the bottom-right (h-1, w-1) using the minimum number of moves, where each move can be to any adjacent free cell (up, down, left, or right).
2. **Intuition**: BFS is suitable for finding the shortest path in an unweighted grid because it explores all neighboring cells level by level. The first time we reach the destination via BFS guarantees the path taken is the shortest.
3. **Algorithm Selection**: BFS is chosen for its efficiency in exploring all possible paths level by level. We maintain a queue to process each cell and its neighbors, marking visited cells to avoid reprocessing.
4. **Complexity Analysis**: The algorithm processes each cell at most once, leading to a time complexity of O(h*w), which is efficient given the constraints (h and w up to 1000).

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
    
    if grid[0][0] != '.' or grid[h-1][w-1] != '.':
        print(-1)
        return
        
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    visited = [[False] * w for _ in range(h)]
    dist = [[-1] * w for _ in range(h)]
    
    q = deque()
    q.append((0, 0))
    visited[0][0] = True
    dist[0][0] = 0
    
    while q:
        r, c = q.popleft()
        if r == h-1 and c == w-1:
            print(dist[r][c])
            return
            
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < h and 0 <= nc < w:
                if not visited[nr][nc] and grid[nr][nc] == '.':
                    visited[nr][nc] = True
                    dist[nr][nc] = dist[r][c] + 1
                    q.append((nr, nc))
                    
    print(-1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line contains the grid dimensions (h, w), followed by h lines representing each row of the grid.
2. **Initial Checks**: The start and end cells must be free ('.'); if not, the output is immediately -1.
3. **BFS Initialization**: The BFS starts from (0,0) with initial distance 0. A queue is used to manage the cells to be processed.
4. **Processing Cells**: For each cell dequeued, its neighbors (up, down, left, right) are checked. Valid neighbors (within bounds, free, and unvisited) are enqueued with an incremented distance.
5. **Termination**: If the destination cell (h-1, w-1) is reached, its distance is printed. If the queue is exhausted without reaching the destination, -1 is printed.

This approach efficiently explores the grid using BFS to find the shortest path or determine unreachability, adhering to the problem constraints.