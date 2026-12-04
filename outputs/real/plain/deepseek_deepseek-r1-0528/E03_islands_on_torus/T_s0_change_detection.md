
The problem is a variation of the classic "Number of Islands" problem. The key difference is that this version uses a **toroidal grid** (wraps around like a donut), whereas the standard problem uses a flat grid without wrap-around edges.

### Key Differences:
1. **Grid Connectivity**:
   - **Standard**: Only adjacent cells within grid bounds (up, down, left, right) are connected.
   - **This Version**: Adjacent cells include wrap-around edges (left-right and top-bottom connections).

2. **Neighbor Handling**:
   - **Standard**: Neighbor coordinates are checked to stay within `[0, h-1]` and `[0, w-1]`.
   - **This Version**: Neighbor coordinates wrap using modulo arithmetic (`(r ± 1) % h`, `(c ± 1) % w`).

3. **Edge Cases**:
   - Islands can span across multiple edges (e.g., an island starting at the top row connects to the bottom row).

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
        grid.append(data[i].strip())
    
    visited = [[False] * w for _ in range(h)]
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    count = 0
    
    for i in range(h):
        for j in range(w):
            if grid[i][j] == '#' and not visited[i][j]:
                count += 1
                queue = collections.deque([(i, j)])
                visited[i][j] = True
                while queue:
                    r, c = queue.popleft()
                    for dr, dc in directions:
                        nr = (r + dr) % h
                        nc = (c + dc) % w
                        if grid[nr][nc] == '#' and not visited[nr][nc]:
                            visited[nr][nc] = True
                            queue.append((nr, nc))
                            
    print(count)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The grid dimensions (`h`, `w`) and grid data are read from standard input.
2. **BFS Initialization**: A `visited` matrix tracks visited land cells. Directions for neighbor checks (up, down, left, right) are defined.
3. **Island Discovery**:
   - For each unvisited land cell (`#`), initiate BFS to mark all connected land cells (considering wrap-around edges).
   - Neighbor coordinates are computed using modulo arithmetic to handle grid wrap-around.
4. **Output**: The total count of islands is printed.

This approach efficiently handles the toroidal grid by adjusting neighbor coordinates during BFS traversal, ensuring correct island counting. The complexity remains optimal at **O(h×w)**.