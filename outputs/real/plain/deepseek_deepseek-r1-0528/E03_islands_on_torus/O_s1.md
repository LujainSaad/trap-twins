To solve this problem, we need to count the number of islands in a grid where each island is a group of connected land cells ('#') surrounded by water ('.'). Two land cells are connected if they are adjacent horizontally or vertically.

### Approach
1. **Problem Analysis**: The problem involves traversing a grid to identify connected components (islands) of land cells. Each island is a maximal group of adjacent land cells (horizontally or vertically connected).
2. **Intuition**: We can use a BFS (Breadth-First Search) approach to explore all connected land cells starting from an unvisited land cell. Each time we encounter an unvisited land cell, we increment the island count and perform BFS to mark all connected land cells as visited.
3. **Algorithm Selection**: BFS is suitable here because it efficiently explores all connected cells level by level. We use a queue to manage the BFS process. To avoid revisiting cells, we mark visited land cells by changing them to water ('.').
4. **Complexity Analysis**: The algorithm processes each cell once, leading to a time complexity of O(h * w), where h and w are the dimensions of the grid. This is optimal for the given constraints (h, w ≤ 1000).

### Solution Code
```python
import collections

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
1. **Reading Input**: The input is read from standard input. The first line contains the grid dimensions (h rows and w columns). The subsequent lines contain the grid itself.
2. **Initialization**: The grid is stored as a list of lists. Directions for neighboring cells (up, down, left, right) are defined for BFS traversal.
3. **Traversal**: For each cell in the grid:
   - If the cell is land ('#'), it signifies the start of a new island. The island count is incremented.
   - BFS is initiated from this cell. All connected land cells are marked as visited (changed to '.') to avoid reprocessing.
4. **BFS Process**: The BFS queue processes each land cell, checks its neighbors, and marks them as visited if they are land cells. This continues until all connected land cells are processed.
5. **Output**: The total count of islands is printed after processing the entire grid.

This approach efficiently counts the islands by leveraging BFS to explore connected components, ensuring optimal performance for large grids.