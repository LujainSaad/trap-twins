To solve this problem, we need to count the number of separate oil fields in a given grid. An oil field consists of connected '#' characters, where connectivity is defined by sharing an edge (up, down, left, right). The solution involves traversing the grid and using a breadth-first search (BFS) to mark all connected '#' characters as visited, counting each connected component as a separate oil field.

### Approach
1. **Problem Analysis**: The problem requires counting connected components in a grid where each component is a group of '#' characters connected horizontally or vertically. The grid dimensions can be up to 1000x1000, so an efficient algorithm is necessary.
2. **Intuition**: We traverse each cell in the grid. Whenever we encounter an unvisited '#' character, we initiate a BFS to explore all connected '#' characters, marking them as visited to avoid reprocessing. Each initiation of BFS corresponds to a new oil field.
3. **Algorithm Selection**: BFS is chosen for its efficiency in exploring connected components without recursion depth issues, which is crucial for large grids. The algorithm processes each cell exactly once, ensuring optimal performance.
4. **Complexity Analysis**: The algorithm processes each cell once, leading to a time complexity of O(h*w), where h and w are the grid dimensions. The space complexity is O(h*w) for storing the grid, which is optimal for the given constraints.

### Solution Code
```python
from collections import deque
import sys

def main():
    data = sys.stdin.read().splitlines()
    if not data:
        print(0)
        return
        
    h, w = map(int, data[0].split())
    grid = []
    for i in range(1, 1+h):
        grid.append(list(data[i].strip()))
    
    if h == 0 or w == 0:
        print(0)
        return
        
    directions = [(0,1), (0,-1), (1,0), (-1,0)]
    count = 0
    
    for i in range(h):
        for j in range(w):
            if grid[i][j] == '#':
                count += 1
                queue = deque()
                queue.append((i, j))
                grid[i][j] = '.'
                
                while queue:
                    x, y = queue.popleft()
                    for dx, dy in directions:
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < h and 0 <= ny < w and grid[nx][ny] == '#':
                            grid[nx][ny] = '.'
                            queue.append((nx, ny))
                            
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line contains the grid dimensions (h rows and w columns), followed by h lines of grid data.
2. **Initialization**: The grid is stored as a list of lists of characters for easy modification. Directions for BFS (right, left, down, up) are defined as coordinate offsets.
3. **Traversal and BFS**: The grid is traversed row-wise. For each unvisited '#' encountered:
   - The oil field count is incremented.
   - A BFS is initiated from the current cell, exploring all connected '#' cells horizontally and vertically.
   - Each visited '#' is marked as '.' to prevent reprocessing.
4. **Output**: The total count of oil fields is printed after processing the entire grid.

This approach efficiently counts connected components using BFS, ensuring optimal performance for large grids by processing each cell exactly once.