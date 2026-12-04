To solve this problem, we need to count the number of separate oil fields in a grid where each oil field consists of connected '#' characters (adjacent horizontally or vertically). The solution involves traversing the grid and using a BFS (Breadth-First Search) approach to mark all connected '#' characters as visited (by changing them to '.') whenever we encounter an unvisited '#' character. Each BFS traversal from an unvisited '#' character counts as one oil field.

### Approach
1. **Problem Analysis**: The problem requires counting connected components (oil fields) in a grid where each component is a group of '#' characters connected horizontally or vertically.
2. **Intuition**: We traverse each cell in the grid. Whenever we find an unvisited '#' (indicating the start of a new oil field), we initiate a BFS to explore all connected '#' characters, marking them as visited to avoid reprocessing.
3. **Algorithm Selection**: BFS is suitable here because it efficiently explores all connected nodes (cells) level by level. We use a queue to manage the BFS process.
4. **Complexity Analysis**: The algorithm processes each cell once. For each '#' character, it checks its four neighbors. Thus, the time complexity is O(h*w), where h and w are the grid dimensions, which is efficient for the given constraints (h, w ≤ 1000).

### Solution Code
```python
import collections

def main():
    h, w = map(int, input().split())
    grid = [list(input().strip()) for _ in range(h)]
    
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    count = 0
    
    for i in range(h):
        for j in range(w):
            if grid[i][j] == '#':
                count += 1
                queue = collections.deque()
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
1. **Reading Input**: The first line reads the grid dimensions (height `h` and width `w`). Subsequent lines read the grid itself.
2. **Initialization**: We define the four possible directions (up, down, left, right) for BFS traversal and initialize the count of oil fields to zero.
3. **Grid Traversal**: For each cell in the grid:
   - If the cell contains '#' (oil), it signifies a new oil field. We increment the count and start BFS.
   - BFS explores all connected '#' cells, marking them as '.' (visited) to avoid reprocessing.
4. **BFS Process**: For each cell dequeued, we check its four neighbors. Valid neighbors (within bounds and containing '#') are marked as visited and enqueued for further exploration.
5. **Output**: After processing all cells, the total count of oil fields is printed.

This approach efficiently counts all connected oil fields by leveraging BFS to explore and mark connected components, ensuring optimal performance for large grids.