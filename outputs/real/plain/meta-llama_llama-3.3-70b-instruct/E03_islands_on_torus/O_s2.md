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
    islands = 0

    def dfs(r, c):
        """
        Perform a depth-first search from the given cell.

        Args:
        r (int): The row index of the cell.
        c (int): The column index of the cell.
        """
        if 0 <= r < rows and 0 <= c < cols and grid[r][c] == '#':
            grid[r][c] = '.'  # Mark the cell as visited
            dfs(r - 1, c)  # Recursively visit the cell above
            dfs(r + 1, c)  # Recursively visit the cell below
            dfs(r, c - 1)  # Recursively visit the cell to the left
            dfs(r, c + 1)  # Recursively visit the cell to the right

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '#':
                islands += 1
                dfs(r, c)  # Start a new depth-first search from this cell

    return islands


def main():
    """
    Read the grid from standard input and print the number of islands to standard output.
    """
    h, w = map(int, input().split())
    grid = [list(input()) for _ in range(h)]
    print(count_islands(grid))


if __name__ == "__main__":
    main()
```