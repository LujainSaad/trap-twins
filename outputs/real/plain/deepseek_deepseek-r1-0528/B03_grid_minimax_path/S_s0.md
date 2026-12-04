To solve this problem, we need to find the minimum total toll a courier has to pay when moving from the top-left corner (0, 0) to the bottom-right corner (h-1, w-1) of a grid. The courier can only move to adjacent blocks (up, down, left, or right), and each block (r, c) has a toll cost of g[r][c]. The total toll is the sum of the tolls of all blocks visited along the path.

### Approach
1. **Problem Analysis**: The problem is essentially finding the shortest path in a grid where each cell has a non-negative toll cost. The courier starts at (0, 0) and must reach (h-1, w-1), moving only to adjacent cells. The total toll is the sum of all tolls of the cells visited along the path.
2. **Intuition**: Since the grid can be large (up to 500x500), we need an efficient algorithm to find the minimum path sum. Dijkstra's algorithm is suitable here because it efficiently finds the shortest path in a graph with non-negative edge weights. Each cell in the grid can be treated as a node, and moving to an adjacent cell has a cost equal to the toll of the destination cell.
3. **Algorithm Selection**: We use Dijkstra's algorithm with a priority queue (min-heap) to explore paths starting from (0, 0). The priority queue helps in always expanding the least costly path first. We maintain a distance matrix `dist` where `dist[r][c]` stores the minimum toll cost to reach (r, c) from (0, 0).
4. **Optimization**: To avoid reprocessing nodes, we skip any node popped from the heap if its stored distance is less than the popped distance (indicating a better path has already been found). This optimization ensures each node is processed at most once, making the algorithm efficient.
5. **Complexity Analysis**: The algorithm processes each node at most once, and each node can have up to four edges (neighbors). With a priority queue, each insertion and extraction operation takes O(log V) time, where V is the number of vertices (h*w). Thus, the total time complexity is O(h*w log(h*w)), which is feasible for the given constraints (h, w ≤ 500).

### Solution Code
```python
import heapq

def main():
    h, w = map(int, input().split())
    grid = []
    for _ in range(h):
        grid.append(list(map(int, input().split())))
    
    INF = 10**18
    dist = [[INF] * w for _ in range(h)]
    dist[0][0] = grid[0][0]
    heap = [(grid[0][0], 0, 0)]
    
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    
    while heap:
        d, r, c = heapq.heappop(heap)
        if d != dist[r][c]:
            continue
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < h and 0 <= nc < w:
                nd = d + grid[nr][nc]
                if nd < dist[nr][nc]:
                    dist[nr][nc] = nd
                    heapq.heappush(heap, (nd, nr, nc))
    
    print(dist[h-1][w-1])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The grid dimensions `h` (rows) and `w` (columns) are read first. Then, the grid itself is read, where each cell contains the toll cost.
2. **Initialization**: A distance matrix `dist` is initialized with a large value (INF) to represent initially unreachable cells. The starting cell (0, 0) is set to its toll cost, and a min-heap is initialized with this cell's cost and coordinates.
3. **Dijkstra's Algorithm**: The algorithm processes each cell by popping the smallest cost cell from the heap. For each neighbor of the current cell, if moving to the neighbor results in a lower cost than previously recorded, the neighbor's cost is updated, and it is pushed into the heap.
4. **Termination**: After processing all relevant cells, the value at `dist[h-1][w-1]` gives the minimum toll cost to reach the bottom-right corner, which is printed as the result.

This approach efficiently computes the minimum toll path by leveraging Dijkstra's algorithm with a priority queue, ensuring optimal performance even for large grids.