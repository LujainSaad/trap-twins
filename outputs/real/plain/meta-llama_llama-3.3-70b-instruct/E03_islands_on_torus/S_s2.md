```python
def count_oil_fields(grid):
    """
    Counts the number of separate oil fields in a given grid.

    Args:
    grid (list): A 2D list of characters, where '#' represents an oil cell and '.' represents an empty cell.

    Returns:
    int: The number of separate oil fields.
    """
    if not grid:
        return 0

    rows, cols = len(grid), len(grid[0])
    visited = [[False] * cols for _ in range(rows)]

    def dfs(r, c):
        """
        Performs a depth-first search from the given cell.

        Args:
        r (int): The row index of the cell.
        c (int): The column index of the cell.
        """
        if r < 0 or r >= rows or c < 0 or c >= cols or visited[r][c] or grid[r][c] == '.':
            return
        visited[r][c] = True
        dfs(r - 1, c)
        dfs(r + 1, c)
        dfs(r, c - 1)
        dfs(r, c + 1)

    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '#' and not visited[r][c]:
                dfs(r, c)
                count += 1

    return count


def main():
    """
    Reads the input from standard input and writes the output to standard output.
    """
    rows, cols = map(int, input().split())
    grid = [list(input().strip()) for _ in range(rows)]
    print(count_oil_fields(grid))


if __name__ == "__main__":
    main()
```