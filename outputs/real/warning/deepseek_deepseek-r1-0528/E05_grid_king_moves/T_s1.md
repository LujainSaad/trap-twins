To solve this problem, we need to find the minimum number of moves required to navigate from the top-left corner to the bottom-right corner of a grid (maze) where each move can be to any adjacent cell (including diagonally adjacent cells). The grid contains walls (represented by '#') that cannot be traversed, and free cells (represented by '.') that can be traversed. The solution involves using a breadth-first search (BFS) to explore all possible paths from the start to the destination, ensuring the shortest path is found due to BFS's property of exploring nodes level by level.

### Approach
1. **Problem Analysis**: The problem involves navigating a grid from the start (0,0) to the destination (h-1, w-1) with moves allowed in all 8 possible directions (including diagonals). The challenge is to find the shortest path (minimum moves) or determine if the destination is unreachable.
2. **Intuition**: BFS is suitable here because it explores all nodes at the present depth level before moving on to nodes at the next depth level. This ensures that the first time we reach the destination, we have the shortest path.
3. **Algorithm Selection**: We use BFS starting from the initial position (0,0). For each cell processed, we check all 8 neighboring cells. If a neighboring cell is free ('.') and unvisited, we mark it with the current distance + 1 and add it to the queue.
4. **Termination Condition**: The BFS terminates when we dequeue the destination cell, at which point we print its distance. If the queue is exhausted without finding the destination, we print -1.
5. **Complexity Analysis**: The algorithm processes each cell at most once, leading to a time complexity of O(h*w). Each cell has up to 8 neighbors, so the total operations are O(8*h*w), which simplifies to O(h*w). Given the constraints (h, w ≤ 1000), this is efficient.

### Solution Code
```python
import sys
from collections import deque

def main():
    data = sys.stdin.read().splitlines()
    if not data:
        print(-1)
        return
    
    h, w = map(int, data[0].split())
    grid = []
    for i in range(1, 1 + h):
        grid.append(data[i].strip())
    
    directions = [(-1, -1), (-1, 0), (-1, 1),
                 (0, -1),           (0, 1),
                 (1, -1),  (1, 0),  (1, 1)]
    
    dist = [[-1] * w for _ in range(h)]
    q = deque()
    dist[0][0] = 0
    q.append((0, 0))
    
    while q:
        x, y = q.popleft()
        if x == h - 1 and y == w - 1:
            print(dist[x][y])
            return
        
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < h and 0 <= ny < w:
                if grid[nx][ny] == '.' and dist[nx][ny] == -1:
                    dist[nx][ny] = dist[x][y] + 1
                    q.append((nx, ny))
    
    print(-1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line contains the grid dimensions (h, w), followed by h lines representing the grid.
2. **Initialization**: A queue is initialized with the starting position (0, 0), and a distance matrix `dist` is initialized to -1 (indicating unvisited cells), except for the start cell which is set to 0.
3. **BFS Execution**: The BFS processes each cell by dequeuing it and checking all 8 neighboring cells. If a neighbor is within bounds, is a free cell ('.'), and hasn't been visited, its distance is set to the current cell's distance + 1, and it is enqueued.
4. **Termination**: If the destination cell (h-1, w-1) is dequeued, its distance is printed, and the program exits. If the queue is exhausted without reaching the destination, -1 is printed.
5. **Efficiency**: The BFS efficiently explores the grid in O(h*w) time, ensuring optimal performance for the given constraints. The use of a queue ensures that cells are processed in the order of their distance from the start, guaranteeing the shortest path upon reaching the destination.