To solve this problem, we need to count the number of islands in a grid where each island is a group of connected land cells (represented by '#'). Two land cells are connected if they are adjacent horizontally or vertically. The solution involves traversing the grid and using a BFS (Breadth-First Search) approach to mark all connected land cells as visited whenever a new island is encountered.

### Approach
1. **Problem Analysis**: The grid consists of '#' (land) and '.' (water) cells. Islands are formed by horizontally or vertically adjacent land cells. The task is to count these islands.
2. **Intuition**: For each unvisited land cell encountered during grid traversal, initiate a BFS to explore all connected land cells, marking them as visited to avoid recounting.
3. **Algorithm Selection**: BFS is suitable here because it efficiently explores all connected land cells level by level. Each BFS initiation from an unvisited land cell corresponds to a new island.
4. **Complexity Analysis**: The algorithm visits each cell once, and each cell is processed in the BFS queue at most once. Thus, the time complexity is O(h*w), where h and w are the grid dimensions. The space complexity is O(h*w) in the worst case (when the queue holds all cells of a large island).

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
                queue = collections.deque([(i, j)])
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
1. **Reading Input**: The input is read from standard input, where the first line contains grid dimensions (h, w), followed by h lines of grid data.
2. **Initialization**: A grid is constructed from the input data. Directions for adjacent cells (up, down, left, right) are defined for BFS traversal.
3. **Traversal and BFS**: The grid is traversed row-wise. For each unvisited land cell ('#'), a BFS is initiated:
   - The cell is marked as visited (changed to '.').
   - The BFS explores all adjacent land cells, marking them as visited and adding them to the queue for further exploration.
4. **Counting Islands**: Each BFS initiation increments the island count, as it represents a new, distinct island.
5. **Output**: The total count of islands is printed after processing the entire grid.

This approach efficiently counts islands by leveraging BFS to explore and mark connected land cells, ensuring optimal performance even for large grids.