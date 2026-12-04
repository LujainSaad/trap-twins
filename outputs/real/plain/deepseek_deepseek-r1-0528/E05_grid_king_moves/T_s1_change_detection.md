This problem is a variation of the classic **Shortest Path in a Grid** problem, specifically with **8-directional movement** (like a chess king's moves). The well-known version typically involves finding the shortest path from a start to an end point in a grid with obstacles, where movement is allowed to adjacent cells in all 8 possible directions (including diagonals).

### Key Differences in This Problem:
1. **Diagonal Movement Constraints**:  
   In some versions of the problem, diagonal moves might require that the adjacent cardinal directions (horizontal/vertical) are free to avoid "cutting corners" through walls. However, this problem explicitly states: *"a diagonal move is allowed even when both cells beside it are walls"*. This means diagonal moves are always allowed to free cells, regardless of neighboring walls.

2. **Guaranteed Start and End States**:  
   The problem specifies that both the top-left (start) and bottom-right (end) cells are guaranteed to be free (`.`), unlike some variations where the start or end might be blocked.

### Solution Approach
The solution uses **Breadth-First Search (BFS)** to explore the grid efficiently. BFS is suitable because it explores all cells level by level, ensuring the first time the destination is reached is via the shortest path. Each move (to any of the 8 adjacent cells) increments the move count by 1.

**Steps:**
1. **Read Input**: Parse grid dimensions and the grid itself.
2. **Initialize BFS**: Start from the top-left cell `(0, 0)` with a move count of 0.
3. **Explore Neighbors**: For each cell dequeued, check all 8 adjacent cells:
   - Skip if out of bounds, blocked (`#`), or already visited.
   - Mark valid free cells (`.`) as visited and enqueue them with an incremented move count.
4. **Termination**: If the destination `(h-1, w-1)` is reached, print the move count. If the queue is exhausted without reaching the destination, print `-1`.

**Complexity:**  
The algorithm processes each cell at most once, resulting in a time complexity of **O(h × w)**, which is efficient for the given constraints (h, w ≤ 1000).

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
    
    directions = [(dx, dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if (dx, dy) != (0, 0)]
    
    visited = [[False] * w for _ in range(h)]
    q = collections.deque()
    visited[0][0] = True
    q.append((0, 0, 0))
    
    while q:
        x, y, d = q.popleft()
        if x == h - 1 and y == w - 1:
            print(d)
            return
            
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < h and 0 <= ny < w:
                if grid[nx][ny] == '.' and not visited[nx][ny]:
                    visited[nx][ny] = True
                    q.append((nx, ny, d + 1))
                    
    print(-1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The first line contains grid dimensions `h` (rows) and `w` (columns). The next `h` lines describe the grid.
2. **BFS Initialization**: Start at `(0, 0)` with initial move count `0`. The 8 possible move directions are defined for exploring neighbors.
3. **Processing Cells**: For each cell dequeued:
   - If it's the destination `(h-1, w-1)`, print the move count and exit.
   - Otherwise, check all 8 neighbors. Valid free neighbors (within bounds, unvisited) are enqueued with an incremented move count.
4. **Termination**: If the destination is unreachable (queue exhausted), print `-1`.

This approach efficiently explores the grid using BFS, leveraging the problem's allowance for unrestricted diagonal moves to find the shortest path or determine unreachability.