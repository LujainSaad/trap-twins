To solve this problem, we need to find the shortest path from the top-left corner to the bottom-right corner of a grid where some cells are blocked by walls. The solution involves using Breadth-First Search (BFS) to explore all possible paths level by level, ensuring the first time we reach the destination is via the shortest path.

### Approach
1. **Problem Analysis**: The grid consists of free cells (`.`) and walls (`#`). The goal is to navigate from the start (top-left) to the end (bottom-right) using the fewest moves, where each move is to an adjacent free cell (up, down, left, or right). If the end is unreachable, we return -1.
2. **Intuition**: BFS is suitable here because it explores all neighboring cells level by level. The first time we reach the destination, we know the path taken is the shortest possible.
3. **Algorithm Selection**: 
   - **BFS**: We start from the initial position (0, 0) and explore each adjacent cell. For each valid (free and unvisited) cell, we mark it as visited and record the distance from the start.
   - **Termination Condition**: If we reach the destination during BFS, we immediately return the recorded distance. If the queue is exhausted without reaching the destination, we return -1.
4. **Complexity Analysis**: The algorithm processes each cell at most once. With a grid of size \( h \times w \), the time complexity is \( O(h \times w) \), which is efficient for the given constraints (up to 1000x1000).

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
    
    dist = [[-1] * w for _ in range(h)]
    q = deque()
    dist[0][0] = 0
    q.append((0, 0))
    ans = -1
    
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    
    while q:
        x, y = q.popleft()
        if x == h-1 and y == w-1:
            ans = dist[x][y]
            break
            
        for dx, dy in directions:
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
1. **Reading Input**: The input is read from standard input. The first line contains the grid dimensions \( h \) (rows) and \( w \) (columns). The subsequent \( h \) lines describe the grid.
2. **Initialization**: A distance matrix `dist` is initialized to -1 (indicating unvisited cells). The start cell (0, 0) is set to 0 (distance from itself) and added to the queue.
3. **BFS Execution**: The BFS loop processes each cell in the queue. For each cell, if it is the destination (bottom-right), the distance is recorded, and the loop breaks. Otherwise, adjacent cells are checked. Valid moves (within bounds, free, and unvisited) are enqueued with an updated distance.
4. **Output Result**: After BFS completes, the result is printed. If the destination was reached, the shortest path distance is printed; otherwise, -1 is printed indicating the destination is unreachable.

This approach efficiently navigates the grid using BFS to find the shortest path or determine unreachability, adhering to the problem constraints and requirements.