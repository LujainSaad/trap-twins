```python
def count_islands(grid):
    """
    Count the number of islands in a grid.
    
    Args:
    grid (list): A 2D list of characters, where '#' represents land and '.' represents water.
    
    Returns:
    int: The number of islands in the grid.
    """
    if not grid:
        return 0

    rows, cols = len(grid), len(grid[0])
    visited = [[False] * cols for _ in range(rows)]

    def dfs(r, c):
        """
        Perform a depth-first search from the given cell.
        
        Args:
        r (int): The row index of the cell.
        c (int): The column index of the cell.
        """
        visited[r][c] = True
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        for dr, dc in directions:
            nr, nc = (r + dr) % rows, (c + dc) % cols
            if grid[nr][nc] == '#' and not visited[nr][nc]:
                dfs(nr, nc)

    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '#' and not visited[r][c]:
                dfs(r, c)
                count += 1

    return count

def main():
    rows, cols = map(int, input().split())
    grid = [input() for _ in range(rows)]
    print(count_islands(grid))

if __name__ == "__main__":
    main()
```