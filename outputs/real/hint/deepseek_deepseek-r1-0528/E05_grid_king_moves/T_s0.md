To solve this problem, we need to find the minimum number of moves required to navigate from the top-left corner to the bottom-right corner of a grid, where each move can be to any adjacent cell (including diagonally adjacent cells). The grid may contain walls that block movement, and we need to handle cases where the destination is unreachable.

### Approach
1. **Problem Analysis**: The problem involves navigating a grid from the start (0,0) to the end (h-1, w-1) with the least number of moves. Each move can be to any of the 8 neighboring cells (up, down, left, right, and the four diagonals). The grid cells can be either free ('.') or blocked ('#'), and the start and end cells are guaranteed to be free.

2. **Intuition**: The problem resembles a shortest path problem in an unweighted grid, where each move has a uniform cost. Breadth-First Search (BFS) is suitable here because it explores all neighboring cells level by level, ensuring the first time we reach the destination gives the shortest path.

3. **Algorithm Selection**: BFS is chosen because it efficiently explores all possible paths level by level. We start from the initial position (0,0) and explore all 8 possible neighboring cells. For each valid (within bounds and free) and unvisited cell, we update its distance and add it to the queue. The process continues until we either reach the destination or exhaust all possibilities.

4. **Optimization**: To optimize, we break early as soon as we set the distance for the destination cell during the BFS traversal. This avoids unnecessary processing of other cells once the shortest path is found.

5. **Complexity Analysis**: The time complexity is O(h * w) since each cell is processed at most once. The space complexity is also O(h * w) to store the distance matrix and the queue.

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
    q = collections.deque()
    dist[0][0] = 0
    q.append((0, 0))
    
    directions = [ (dx, dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if dx != 0 or dy != 0 ]
    
    ans = -1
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
                    if nx == h-1 and ny == w-1:
                        ans = dist[nx][ny]
                        break
                    q.append((nx, ny))
        if ans != -1:
            break
            
    print(ans)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line contains the grid dimensions (height `h` and width `w`), followed by `h` lines representing the grid.
2. **Initial Checks**: The start and end cells are checked to ensure they are free (though the problem guarantees this, it's a safeguard).
3. **BFS Initialization**: A distance matrix `dist` is initialized to -1 (indicating unvisited cells), and the starting cell (0,0) is set to 0 (distance to itself). The queue is initialized with the starting cell.
4. **BFS Execution**: The BFS processes each cell by exploring all 8 neighboring cells. For each valid (within grid bounds and free) and unvisited neighbor, the distance is updated, and the neighbor is enqueued. If the destination cell is encountered during this process, the distance is recorded, and the loop breaks early.
5. **Output Result**: The distance to the destination cell is printed if reachable; otherwise, -1 is printed.

This approach efficiently navigates the grid using BFS, ensuring the shortest path is found by leveraging the level-order traversal property of BFS, which guarantees the first encounter of the destination is the shortest path. The early termination upon finding the destination optimizes the solution.