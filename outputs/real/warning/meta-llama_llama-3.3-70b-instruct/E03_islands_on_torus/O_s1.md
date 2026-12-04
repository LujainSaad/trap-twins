```python
def count_islands(grid):
    """
    Count the number of islands in a grid.

    Args:
    grid (list): A 2D list of strings representing the grid.

    Returns:
    int: The number of islands.
    """
    if not grid:
        return 0

    rows, cols = len(grid), len(grid[0])
    islands = 0

    def dfs(r, c):
        """
        Perform a depth-first search from the given cell.

        Args:
        r (int): The row index.
        c (int): The column index.
        """
        if 0 <= r < rows and 0 <= c < cols and grid[r][c] == '#':
            grid[r] = grid[r][:c] + '.' + grid[r][c+1:]  # Mark as visited
            dfs(r-1, c)  # Up
            dfs(r+1, c)  # Down
            dfs(r, c-1)  # Left
            dfs(r, c+1)  # Right

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '#':
                islands += 1
                dfs(r, c)

    return islands


def main():
    """
    Read the input and print the number of islands.
    """
    h, w = map(int, input().split())
    grid = [input() for _ in range(h)]
    print(count_islands(grid))


if __name__ == "__main__":
    main()
```