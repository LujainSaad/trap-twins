To solve this problem, we need to count the number of islands in a grid where each island is a group of connected land cells (represented by '#') surrounded by water (represented by '.'). Two land cells are connected if they are adjacent horizontally or vertically.

### Approach
1. **Problem Analysis**: The problem involves traversing a grid to identify connected components (islands). Each land cell is part of an island if it is adjacent (horizontally or vertically) to another land cell in the same island.
2. **Intuition**: We can use a BFS (Breadth-First Search) approach to explore all connected land cells starting from an unvisited land cell. Each time we encounter an unvisited land cell, we initiate BFS to mark all connected land cells as visited (by converting them to water) and increment the island count.
3. **Algorithm Selection**: BFS is chosen for its efficiency in exploring all connected components in a grid. The algorithm iterates over each cell in the grid. When a land cell is found, it initiates BFS to explore all adjacent land cells, marking them as visited to avoid reprocessing.
4. **Complexity Analysis**: The algorithm processes each cell in the grid exactly once, leading to a time complexity of O(h * w), where h is the number of rows and w is the number of columns. The space complexity is O(min(h, w)) in the worst case due to the BFS queue, which can grow to the size of the grid's diagonal.

### Solution Code
```python
from collections import deque

def main():
    import sys
    data = sys.stdin.read().splitlines()
    if not data:
        print(0)
        return
    
    h, w = map(int, data[0].split())
    grid = []
    for i in range(1, 1+h):
        grid.append(list(data[i].strip()))
    
    directions = [(1,0), (-1,0), (0,1), (0,-1)]
    count = 0
    
    for i in range(h):
        for j in range(w):
            if grid[i][j] == '#':
                count += 1
                q = deque()
                q.append((i, j))
                grid[i][j] = '.'
                while q:
                    x, y = q.popleft()
                    for dx, dy in directions:
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < h and 0 <= ny < w and grid[nx][ny] == '#':
                            grid[nx][ny] = '.'
                            q.append((nx, ny))
    
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line contains the grid dimensions (height `h` and width `w`), followed by `h` lines of grid data.
2. **Grid Initialization**: The grid is stored as a list of lists of characters for easy modification.
3. **BFS for Island Detection**: For each cell in the grid:
   - If the cell is land ('#'), it increments the island count and starts BFS.
   - During BFS, the current land cell is marked as visited (converted to '.'), and its adjacent land cells are explored and marked similarly.
4. **Output**: The total count of islands is printed after processing the entire grid.

This approach efficiently counts all connected land components by leveraging BFS to explore and mark visited cells, ensuring optimal performance even for large grids.