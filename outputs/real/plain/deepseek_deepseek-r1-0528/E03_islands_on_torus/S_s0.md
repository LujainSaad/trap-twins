To solve this problem, we need to count the number of separate oil fields in a grid where each cell is either an oil cell ('#') or an empty cell ('.'). Oil cells that are adjacent horizontally or vertically belong to the same oil field. The solution involves traversing the grid to identify all connected components of oil cells.

### Approach
1. **Problem Analysis**: The problem is essentially about finding connected components in a grid where adjacency is defined by sharing a side (up, down, left, right). Each connected component of '#' cells represents an oil field.
2. **Intuition**: We can use a BFS (Breadth-First Search) approach to explore all cells connected to a starting oil cell. Each time we encounter an unvisited oil cell, we initiate a BFS to mark all connected oil cells as visited and increment the field count.
3. **Algorithm Selection**: BFS is suitable here because it efficiently explores all adjacent cells level by level, ensuring all connected cells are processed. We maintain a visited matrix to keep track of processed cells and avoid revisiting them.
4. **Complexity Analysis**: The algorithm processes each cell once, leading to a time complexity of O(h*w), where h and w are the dimensions of the grid. The space complexity is also O(h*w) due to the storage required for the visited matrix.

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
        grid.append(data[i].strip())
    
    visited = [[False] * w for _ in range(h)]
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    count = 0
    
    for i in range(h):
        for j in range(w):
            if grid[i][j] == '#' and not visited[i][j]:
                count += 1
                queue = collections.deque()
                queue.append((i, j))
                visited[i][j] = True
                while queue:
                    x, y = queue.popleft()
                    for dx, dy in directions:
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < h and 0 <= ny < w:
                            if grid[nx][ny] == '#' and not visited[nx][ny]:
                                visited[nx][ny] = True
                                queue.append((nx, ny))
    
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line contains the grid dimensions (height `h` and width `w`), followed by `h` lines representing the grid.
2. **Initialization**: A `visited` matrix is initialized to keep track of visited cells. The `directions` list defines the four possible adjacent moves (up, down, left, right).
3. **Traversal**: For each cell in the grid, if it is an unvisited oil cell ('#'), we initiate a BFS:
   - Increment the field count.
   - Mark the starting cell as visited and enqueue it.
   - Process each cell in the queue by exploring its adjacent cells. Valid adjacent oil cells are marked as visited and enqueued for further processing.
4. **Output**: After processing all cells, the total count of oil fields is printed.

This approach efficiently counts all connected oil fields by leveraging BFS to explore each connected component once, ensuring optimal performance even for large grids.