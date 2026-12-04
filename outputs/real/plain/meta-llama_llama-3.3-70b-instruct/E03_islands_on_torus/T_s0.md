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
        if r < 0 or r >= rows or c < 0 or c >= cols or visited[r][c] or grid[r][c] == '.':
            return

        visited[r][c] = True

        # Explore neighboring cells, considering the grid as a torus
        dfs((r - 1) % rows, c)
        dfs((r + 1) % rows, c)
        dfs(r, (c - 1) % cols)
        dfs(r, (c + 1) % cols)

    island_count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '#' and not visited[r][c]:
                dfs(r, c)
                island_count += 1

    return island_count


def main():
    """
    Read the grid from standard input and print the number of islands.
    """
    rows, cols = map(int, input().split())
    grid = [list(input().strip()) for _ in range(rows)]

    island_count = count_islands(grid)
    print(island_count)


if __name__ == "__main__":
    main()
```