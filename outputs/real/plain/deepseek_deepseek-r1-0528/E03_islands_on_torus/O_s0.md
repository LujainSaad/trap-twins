To solve this problem, we need to count the number of islands in a grid where each island is a group of connected land cells ('#') surrounded by water ('.'). Two land cells are considered connected if they are adjacent horizontally or vertically.

### Approach
1. **Problem Analysis**: The problem involves traversing a grid to identify connected components (islands) of land cells. Each land cell is part of exactly one island, and islands are separated by water cells.
2. **Intuition**: We can use a BFS (Breadth-First Search) approach to explore all connected land cells starting from an unvisited land cell. Each time we encounter an unvisited land cell, we initiate BFS to mark all connected land cells as visited, incrementing the island count each time we start a new BFS.
3. **Algorithm Selection**: BFS is suitable here because it efficiently explores all connected land cells level by level. We maintain a visited matrix to keep track of which land cells have been processed to avoid revisiting them.
4. **Complexity Analysis**: The algorithm processes each cell in the grid exactly once. For each land cell, it checks its four neighbors. Hence, the time complexity is O(h*w), where h and w are the dimensions of the grid. The space complexity is O(h*w) for the visited matrix.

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
        grid.append(data[i].strip())
    
    visited = [[False] * w for _ in range(h)]
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    island_count = 0
    
    for i in range(h):
        for j in range(w):
            if grid[i][j] == '#' and not visited[i][j]:
                island_count += 1
                queue = deque()
                queue.append((i, j))
                visited[i][j] = True
                
                while queue:
                    x, y = queue.popleft()
                    for dx, dy in directions:
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < h and 0 <= ny < w:
                            if not visited[nx][ny] and grid[nx][ny] == '#':
                                visited[nx][ny] = True
                                queue.append((nx, ny))
                                
    print(island_count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line contains the grid dimensions (h rows and w columns), followed by h lines of grid data.
2. **Initialization**: A visited matrix is initialized to keep track of visited land cells. Directions for moving to adjacent cells (up, down, left, right) are defined.
3. **Traversal**: The grid is traversed cell by cell. For each unvisited land cell encountered, the island count is incremented, and BFS is initiated to mark all connected land cells as visited.
4. **BFS Exploration**: For each land cell in the BFS queue, adjacent cells are checked. Valid adjacent land cells (within grid bounds and unvisited) are added to the queue and marked as visited.
5. **Output**: The total count of islands is printed after processing the entire grid.

This approach efficiently counts all islands by leveraging BFS to explore connected components, ensuring optimal performance even for large grids.