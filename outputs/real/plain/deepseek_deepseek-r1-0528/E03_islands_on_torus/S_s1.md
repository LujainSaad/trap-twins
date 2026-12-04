To solve this problem, we need to count the number of separate oil fields in a given grid. Each oil field consists of connected '#' characters, where connectivity is defined by sharing a side (up, down, left, or right). The solution involves traversing the grid to identify all connected components of '#' characters.

### Approach
1. **Problem Analysis**: The problem requires counting connected components in a grid where each cell is either '#' (oil) or '.' (empty). Two '#' cells are connected if they are adjacent horizontally or vertically.
2. **Intuition**: We can use a depth-first search (DFS) or breadth-first search (BFS) to explore each connected component starting from an unvisited '#' cell. Each time we encounter an unvisited '#' cell, we initiate a DFS/BFS to mark all connected '#' cells as visited, incrementing the count of oil fields each time we start a new search.
3. **Algorithm Selection**: Given the grid size (up to 1000x1000), an iterative DFS is chosen to avoid recursion depth issues and efficiently manage memory. The algorithm involves:
   - Reading the grid dimensions and the grid itself.
   - Initializing a visited matrix to keep track of visited cells.
   - Iterating over each cell in the grid. For each unvisited '#' cell, increment the field count and perform DFS to mark all connected '#' cells as visited.
4. **Complexity Analysis**: The algorithm processes each cell exactly once, leading to a time complexity of O(h*w), where h and w are the grid dimensions. The space complexity is O(h*w) for the visited matrix.

### Solution Code
```python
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
    directions = [(1,0), (-1,0), (0,1), (0,-1)]
    count = 0

    for i in range(h):
        for j in range(w):
            if grid[i][j] == '#' and not visited[i][j]:
                count += 1
                stack = [(i, j)]
                visited[i][j] = True
                while stack:
                    x, y = stack.pop()
                    for dx, dy in directions:
                        nx = x + dx
                        ny = y + dy
                        if 0 <= nx < h and 0 <= ny < w:
                            if grid[nx][ny] == '#' and not visited[nx][ny]:
                                visited[nx][ny] = True
                                stack.append((nx, ny))
                                
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, where the first line contains the grid dimensions (h rows and w columns), followed by h lines representing the grid.
2. **Initialization**: A visited matrix of size h x w is initialized to keep track of visited cells. Four possible movement directions (down, up, right, left) are defined for neighbor checks.
3. **Traversal**: For each cell in the grid:
   - If the cell contains '#' and is unvisited, it signifies the start of a new oil field. The count is incremented, and DFS is initiated from this cell.
   - DFS involves using a stack to explore all connected '#' cells. Each visited cell is marked to avoid reprocessing.
4. **Output**: The total count of oil fields is printed after processing all cells.

This approach efficiently counts all connected oil fields by leveraging iterative DFS to handle large grids without recursion issues. The solution ensures optimal performance with linear time complexity relative to grid size.