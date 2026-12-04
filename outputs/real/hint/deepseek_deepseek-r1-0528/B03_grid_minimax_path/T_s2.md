To solve this problem, we need to find the minimum possible cost of a path from the top-left cell to the bottom-right cell in a grid, where the cost is defined as the maximum height encountered along the path. The solution involves efficiently determining the smallest maximum height that allows such a path to exist.

### Approach
1. **Problem Analysis**: The problem requires finding a path from the start (top-left) to the end (bottom-right) cell in a grid such that the maximum height along the path is minimized. The key insight is that the optimal path will have a maximum height that is just sufficient to connect the start and end cells through adjacent cells (up, down, left, right) without exceeding this height.

2. **Union-Find Data Structure**: We use the union-find (disjoint set) data structure to efficiently manage and check connectivity between cells. The algorithm processes cells in increasing order of their heights. By doing so, we ensure that the moment the start and end cells become connected, the current cell's height is the minimal maximum height required for the path.

3. **Processing Cells**: We sort all cells based on their heights. Starting from the smallest height, we process each cell, mark it as added, and check its neighboring cells. If a neighboring cell has already been added, we union the current cell with the neighbor. After processing each cell, we check if the start and end cells are connected. If they are, the current cell's height is our answer.

4. **Early Termination**: The algorithm terminates as soon as the start and end cells are connected, ensuring optimal performance without unnecessary processing.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    h = int(data[0])
    w = int(data[1])
    grid = []
    idx = 2
    for i in range(h):
        row = list(map(int, data[idx:idx+w]))
        grid.append(row)
        idx += w

    n = h * w
    if n == 0:
        print(0)
        return

    parent = list(range(n))
    rank = [0] * n

    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    def union(x, y):
        rx = find(x)
        ry = find(y)
        if rx == ry:
            return
        if rank[rx] < rank[ry]:
            parent[rx] = ry
        elif rank[rx] > rank[ry]:
            parent[ry] = rx
        else:
            parent[ry] = rx
            rank[rx] += 1

    cells = []
    for i in range(h):
        for j in range(w):
            cells.append((grid[i][j], i, j))
    
    cells.sort(key=lambda x: x[0])
    
    added = [[False] * w for _ in range(h)]
    directions = [(0,1), (0,-1), (1,0), (-1,0)]
    start_index = 0
    end_index = h * w - 1

    for val, i, j in cells:
        idx = i * w + j
        added[i][j] = True
        for dx, dy in directions:
            ni = i + dx
            nj = j + dy
            if 0 <= ni < h and 0 <= nj < w and added[ni][nj]:
                nidx = ni * w + nj
                if find(idx) != find(nidx):
                    union(idx, nidx)
        if find(start_index) == find(end_index):
            print(val)
            return

    print(cells[-1][0])

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, which includes the grid dimensions (height `h` and width `w`) and the grid itself.
2. **Initialization**: The union-find data structure is initialized with each cell as its own parent. The `rank` array helps in optimizing the union operations.
3. **Sorting Cells**: All cells are stored in a list along with their coordinates and sorted by their heights in ascending order.
4. **Processing Cells**: Each cell is processed in order of increasing height. For each cell, its neighbors are checked. If a neighbor has been processed (i.e., added to the current set), the current cell is unioned with the neighbor.
5. **Connectivity Check**: After processing each cell, the algorithm checks if the start (top-left) and end (bottom-right) cells are connected. If they are, the current cell's height is printed as the result, and the program exits.
6. **Final Output**: If the loop completes without finding a connection (which shouldn't happen for a connected grid), the height of the last processed cell is printed as a fallback.

This approach efficiently determines the minimal maximum height required for a path by leveraging union-find and processing cells in increasing order of height, ensuring optimal performance.