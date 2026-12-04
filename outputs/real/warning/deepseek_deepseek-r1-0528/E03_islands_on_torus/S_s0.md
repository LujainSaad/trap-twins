
To solve this problem, we need to count the number of separate oil fields in a grid where each oil field consists of connected '#' characters. Two '#' characters are considered connected if they are adjacent horizontally or vertically (not diagonally). The solution involves traversing the grid and using a breadth-first search (BFS) to mark all connected '#' characters as visited, thereby identifying each distinct oil field.

### Approach
1. **Problem Analysis**: The problem requires counting connected components (oil fields) in a grid where each component is a group of '#' characters connected by their sides. The grid dimensions can be up to 1000x1000, so an efficient algorithm is necessary.
2. **Intuition**: We traverse each cell in the grid. Whenever we encounter an unvisited '#' character, we initiate a BFS to explore all connected '#' characters, marking them as visited to avoid reprocessing. Each BFS initiation corresponds to a new oil field.
3. **Algorithm Selection**: BFS is chosen for its efficiency in exploring connected components in a grid. We use a queue to manage the BFS process, exploring each cell's neighbors (up, down, left, right) and marking them as visited by changing '#' to '.'.
4. **Complexity Analysis**: The algorithm processes each cell once. For each '#' cell, BFS processes its neighbors in constant time. The overall time complexity is O(h*w), where h and w are the grid dimensions, which is optimal for the problem constraints.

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
    
    directions = [(1,0), (-1,0), (0,1), (0,-1)]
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
1. **Reading Input**: The input is read from standard input, where the first line contains the grid dimensions (height `h` and width `w`), followed by `h` lines representing the grid.
2. **Initialization**: The grid is stored as a list of lists. A queue is used for BFS, and directions for moving to adjacent cells (up, down, left, right) are defined.
3. **Traversal**: For each cell in the grid, if it contains '#' (indicating unprocessed oil), we increment the oil field count and start BFS:
   - The current cell is marked as visited (by changing '#' to '.').
   - The BFS explores all adjacent '#' cells, marking them as visited and adding them to the queue for further exploration.
4. **Output**: After processing all cells, the total count of oil fields is printed.

This approach efficiently counts all connected oil fields by leveraging BFS to explore and mark connected components, ensuring optimal performance even for large grids.