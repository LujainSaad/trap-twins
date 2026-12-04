```python
def count_islands(grid):
    if not grid:
        return 0

    rows, cols = len(grid), len(grid[0])
    visited = [[False] * cols for _ in range(rows)]

    def dfs(r, c):
        if r < 0 or c < 0 or r >= rows or c >= cols or visited[r][c] or grid[r][c] == '.':
            return
        visited[r][c] = True
        dfs((r - 1) % rows, c)
        dfs((r + 1) % rows, c)
        dfs(r, (c - 1) % cols)
        dfs(r, (c + 1) % cols)

    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '#' and not visited[r][c]:
                dfs(r, c)
                count += 1

    return count

h, w = map(int, input().split())
grid = [input() for _ in range(h)]

print(count_islands(grid))
```