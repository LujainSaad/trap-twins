This problem is a variant of the well-known **Shortest Path in a Binary Matrix** problem (similar to LeetCode 1091). Here's a comparison:

### Key Similarities
1. **Grid Structure**: Both use a 2D grid with free cells (.) and obstacles (#).
2. **Movement**: Both allow 8-directional movement (including diagonals).
3. **Objective**: Both seek the shortest path from top-left to bottom-right.

### Key Differences
1. **Input Representation**:
   - **Classic Problem**: Uses 0/1 for free/blocked cells.
   - **This Version**: Uses '.'/'#' characters and reads dimensions separately.

2. **Path Length Definition**:
   - **Classic Problem**: Outputs number of **cells visited** (e.g., start cell counts as 1).
   - **This Version**: Outputs number of **moves** (edges traversed), which is `(cells visited) - 1`.

3. **Guarantees**:
   - **This Version**: Explicitly states start/end cells are always free.
   - **Classic Problem**: May require checking start/end cell accessibility.

4. **Movement Clarification**:
   - **This Version**: Explicitly allows diagonal moves even when adjacent cells are walls (no path validation needed beyond checking the target cell).

### Example Comparison
For a 2x2 grid:
```text
Input (Classic):  [[0,1],
                  [1,0]]
Input (This):     "2 2\n.#\n#."
```
- **Classic Output**: 2 (cells: [0,0] → [1,1])
- **This Output**: 1 (move: [0,0] → [1,1])

The core BFS approach remains identical, but distance tracking differs by 1 due to move/cell counting semantics.