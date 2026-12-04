To solve this problem, we need to find the minimum number of moves required to navigate from the top-left corner to the bottom-right corner of a grid, where each move can be to any adjacent cell (including diagonally adjacent cells). The grid contains walls (represented by '#') that cannot be traversed, and the top-left and bottom-right cells are guaranteed to be free (represented by '.').

### Approach
1. **Problem Analysis**: The problem involves navigating a grid from the start position (0,0) to the end position (h-1, w-1) with the ability to move in any of the 8 possible directions (including diagonals) in one move. The challenge is to find the shortest path in terms of the number of moves, considering that walls block movement.
2. **Intuition**: The problem can be modeled as an unweighted graph where each cell is a node connected to its 8 adjacent cells. The shortest path in such a graph can be efficiently found using Breadth-First Search (BFS), which explores all nodes level by level, ensuring the first time a node is visited is via the shortest path.
3. **Algorithm Selection**: BFS is chosen because it naturally explores all possible paths level by level, making it ideal for finding the shortest path in an unweighted grid. Each move (step) has a uniform cost, so BFS guarantees the shortest path when the destination is first reached.
4. **Complexity Analysis**: The grid has dimensions h x w, leading to O(h*w) nodes. Each node processes up to 8 neighbors, resulting in O(8*h*w) operations, which simplifies to O(h*w). Given the constraints (h, w ≤ 1000), the total operations are manageable (up to 8 million), which is feasible for Python.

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
    directions = [(dr, dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1) if dr != 0 or dc != 0]
    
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
                    
    print(dist[h-1][w-1] if dist[h-1][w-1] != -1 else -1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line contains the grid dimensions (h, w), followed by h lines describing the grid.
2. **Initial Checks**: The start and end positions are checked to ensure they are not walls (though the problem guarantees they are free).
3. **Distance Initialization**: A 2D list `dist` is initialized to -1 (indicating unvisited nodes), except for the start position (0,0) which is set to 0.
4. **BFS Setup**: A queue is initialized with the start position. The BFS processes each node by exploring all 8 possible adjacent cells. Valid moves are to free ('.') and unvisited cells.
5. **Termination Condition**: The BFS terminates early if the end position (h-1, w-1) is reached, ensuring efficiency.
6. **Output Result**: The distance to the end position is printed if reachable; otherwise, -1 is printed.

This approach efficiently navigates the grid using BFS to find the shortest path, leveraging the properties of unweighted graphs and BFS for optimal pathfinding.