To solve this problem, we need to find the minimum total toll a courier has to pay when moving from the top-left corner (0, 0) to the bottom-right corner (h-1, w-1) of a grid. The courier can only move to adjacent blocks (up, down, left, or right), and each block's toll is included in the total toll when entered. 

### Approach
1. **Problem Analysis**: The problem is essentially finding the shortest path in a grid where each cell has a non-negative toll. The total toll is the sum of all tolls from the starting cell to the destination cell, inclusive. Given the constraints (grid size up to 500x500), a brute-force approach is infeasible. Instead, we use Dijkstra's algorithm, which efficiently finds the shortest path in a graph with non-negative weights.
2. **Dijkstra's Algorithm**: 
   - **Initialization**: We start by reading the grid dimensions and the grid itself. We initialize a distance matrix `dist` with a large value (infinity) except for the starting cell (0, 0), which is set to its toll value.
   - **Priority Queue**: We use a min-heap (priority queue) to process cells in order of increasing total toll. The heap starts with the starting cell (0, 0) and its toll.
   - **Processing Cells**: For each cell popped from the heap, if it's the destination, we break out of the loop. Otherwise, we check its four neighbors. For each neighbor, if the new toll (current toll + neighbor's toll) is less than the known toll for that neighbor, we update the neighbor's toll and push it into the heap.
3. **Termination**: Once the destination cell is popped from the heap, we know we have the minimum toll, so we break early and output the toll. If the loop completes without breaking (though unlikely given the problem constraints), we output the toll from the distance matrix.

### Solution Code
```python
import heapq

def main():
    import sys
    data = sys.stdin.read().split()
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
    
    while heap:
        toll, r, c = heapq.heappop(heap)
        if r == h-1 and c == w-1:
            break
        if toll != dist[r][c]:
            continue
        for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            nr = r + dr
            nc = c + dc
            if 0 <= nr < h and 0 <= nc < w:
                nt = toll + grid[nr][nc]
                if nt < dist[nr][nc]:
                    dist[nr][nc] = nt
                    heapq.heappush(heap, (nt, nr, nc))
                    
    print(dist[h-1][w-1])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the large grid size. The first two values are the grid dimensions `h` (rows) and `w` (columns). The subsequent values form the grid itself.
2. **Initialization**: The distance matrix `dist` is initialized with a very large value (infinity) to represent initially unreachable cells. The starting cell (0, 0) is set to its toll value.
3. **Priority Queue**: The min-heap starts with the starting cell (0, 0) and its toll. The heap processes cells in order of increasing toll.
4. **Processing Loop**: For each cell processed:
   - If the cell is the destination (h-1, w-1), the loop breaks early.
   - If the cell's toll in the heap is outdated (doesn't match the current toll in `dist`), it is skipped.
   - Each adjacent cell (up, down, left, right) is checked. If moving to an adjacent cell results in a lower toll than currently recorded, the toll is updated, and the cell is added to the heap.
5. **Output**: After breaking from the loop (or processing all cells), the toll for the destination cell (h-1, w-1) is printed, which is the minimum total toll required.

This approach efficiently computes the minimum toll path using Dijkstra's algorithm, leveraging a priority queue for optimal performance, especially important given the grid size constraints.