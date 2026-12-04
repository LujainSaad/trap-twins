To solve this problem, we need to find the minimum total toll a courier has to pay when traveling from the top-left corner (0, 0) to the bottom-right corner (h-1, w-1) of a grid. The courier can move to any adjacent block (up, down, left, or right), and each time they enter a block, they pay the toll associated with that block. The starting block's toll is also included in the total cost.

### Approach
1. **Problem Analysis**: The problem is essentially finding the shortest path in a grid where each cell has a non-negative toll. The total toll is the sum of all tolls of the blocks visited along the path. Given the constraints (grid size up to 500x500), a brute-force approach is infeasible. Instead, we use Dijkstra's algorithm, which efficiently finds the shortest path in a graph with non-negative weights.
2. **Dijkstra's Algorithm**: 
   - **Initialization**: We start at (0, 0) with a cost equal to the toll of this block. We maintain a distance matrix `dist` where each entry `dist[r][c]` stores the minimum toll cost to reach (r, c) from (0, 0). Initially, all entries are set to a large value (infinity), except `dist[0][0]` which is set to `grid[0][0]`.
   - **Priority Queue**: We use a min-heap (priority queue) to process cells in order of increasing toll cost. The heap starts with the initial cell (0, 0).
   - **Processing Cells**: For each cell (r, c) popped from the heap, we check its four neighbors. For each neighbor (nr, nc), if moving to it results in a lower total toll than the current known toll for (nr, nc), we update `dist[nr][nc]` and push the new cost into the heap.
3. **Termination**: The algorithm terminates when the heap is empty. The value `dist[h-1][w-1]` will then hold the minimum total toll to reach the destination.

### Solution Code
```python
import heapq

def main():
    import sys
    data = sys.stdin.read().split()
    if not data:
        return
    
    h = int(data[0])
    w = int(data[1])
    grid = []
    index = 2
    for i in range(h):
        row = list(map(int, data[index:index+w]))
        grid.append(row)
        index += w
        
    INF = 10**18
    dist = [[INF] * w for _ in range(h)]
    dist[0][0] = grid[0][0]
    
    heap = []
    heapq.heappush(heap, (grid[0][0], 0, 0))
    
    directions = [(1,0), (-1,0), (0,1), (0,-1)]
    
    while heap:
        cost, r, c = heapq.heappop(heap)
        if cost != dist[r][c]:
            continue
        for dr, dc in directions:
            nr = r + dr
            nc = c + dc
            if 0 <= nr < h and 0 <= nc < w:
                new_cost = cost + grid[nr][nc]
                if new_cost < dist[nr][nc]:
                    dist[nr][nc] = new_cost
                    heapq.heappush(heap, (new_cost, nr, nc))
                    
    print(dist[h-1][w-1])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the grid size. The first two values are the grid dimensions (h, w), followed by h lines of w integers each representing the toll grid.
2. **Initialization**: The distance matrix `dist` is initialized with a very large number (INF) to represent initially unreachable cells. The starting cell (0, 0) is set to its toll value.
3. **Priority Queue**: The heap starts with the initial cell (0, 0) and its toll. The algorithm processes each cell by popping the smallest cost cell from the heap.
4. **Neighbor Processing**: For each cell, the algorithm checks its four neighbors. If moving to a neighbor reduces the known toll cost to reach that neighbor, the neighbor's cost is updated, and it is added to the heap for further processing.
5. **Output Result**: After processing all relevant cells, the value at `dist[h-1][w-1]` is printed, representing the minimum toll cost to reach the destination.

This approach efficiently computes the minimum toll path using Dijkstra's algorithm, leveraging a priority queue to explore the least costly paths first, ensuring optimal performance even for large grids.