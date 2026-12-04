To solve this problem, we need to count the number of islands in a grid where each island is a connected group of land cells ('#') surrounded by water ('.'). The connectivity is defined by adjacent cells in four directions: up, down, left, and right.

### Approach
1. **Problem Analysis**: The problem involves traversing a grid to identify connected components (islands) of land cells. Each land cell is part of an island if it is adjacent (horizontally or vertically) to another land cell in the same island.
2. **Intuition**: We can use a BFS (Breadth-First Search) approach to explore all connected land cells starting from an unvisited land cell. Each time we encounter an unvisited land cell, we initiate a BFS to mark all connected land cells as visited (by converting them to water), thereby counting each connected component as one island.
3. **Algorithm Selection**: BFS is suitable here because it efficiently explores all adjacent cells level by level, ensuring that all connected land cells are processed and marked as visited. This avoids revisiting cells and ensures each island is counted only once.
4. **Complexity Analysis**: The algorithm processes each cell in the grid exactly once. For each land cell, BFS processes its adjacent cells. Thus, the time complexity is O(h * w), where h is the number of rows and w is the number of columns. The space complexity is O(h * w) in the worst case (when the grid is filled with land, and the BFS queue holds all cells).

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
    for i in range(1, 1 + h):
        grid.append(list(data[i].strip()))
    
    if h == 0 or w == 0:
        print(0)
        return
        
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    island_count = 0
    
    for i in range(h):
        for j in range(w):
            if grid[i][j] == '#':
                island_count += 1
                queue = collections.deque([(i, j)])
                grid[i][j] = '.'
                
                while queue:
                    x, y = queue.popleft()
                    for dx, dy in directions:
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < h and 0 <= ny < w and grid[nx][ny] == '#':
                            grid[nx][ny] = '.'
                            queue.append((nx, ny))
                            
    print(island_count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line contains the grid dimensions (height `h` and width `w`), followed by `h` lines representing the grid.
2. **Initial Checks**: If the grid dimensions are zero, the output is zero since there are no islands.
3. **BFS Initialization**: For each cell in the grid, if it is an unvisited land cell ('#'), we increment the island count and start a BFS:
   - The starting cell is marked as visited (converted to '.').
   - The BFS explores all adjacent land cells (up, down, left, right), marks them as visited, and continues until all connected land cells are processed.
4. **Output Result**: After processing all cells, the total count of islands is printed.

This approach efficiently counts all connected land components by leveraging BFS to explore and mark visited cells, ensuring optimal performance even for large grids.