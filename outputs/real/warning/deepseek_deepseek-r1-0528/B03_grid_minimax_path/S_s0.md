To solve this problem, we need to find the minimum total toll a courier has to pay while moving from the top-left corner to the bottom-right corner of a grid. The courier can only move to adjacent blocks (up, down, left, or right), and the toll includes the starting block and every block visited along the path.

### Approach
1. **Problem Analysis**: The problem is essentially finding the shortest path in a grid where each cell has a non-negative toll. The total toll is the sum of the tolls of all visited cells. This resembles the classic Dijkstra's algorithm problem, where we find the minimum cost path from a start point to an end point in a graph with non-negative edge weights.
2. **Intuition**: Since the grid can be large (up to 500x500), Dijkstra's algorithm is suitable because it efficiently finds the shortest path in graphs with non-negative weights using a priority queue (min-heap). The algorithm processes nodes in order of increasing path cost, ensuring the first time we reach the destination, we have the minimum cost.
3. **Algorithm Selection**: We use Dijkstra's algorithm:
   - **Initialization**: Start at the top-left cell (0, 0) with a cost equal to its toll.
   - **Priority Queue**: Use a min-heap to always expand the least costly path next.
   - **Distance Tracking**: Maintain a 2D array `dist` to store the minimum cost to reach each cell. Initialize all distances to infinity except the start cell.
   - **Relaxation**: For each cell, explore its neighbors. If moving to a neighbor results in a lower cost, update the neighbor's cost and push it into the heap.
4. **Complexity Analysis**: The algorithm processes each cell at most once, and each cell can have up to four edges. The heap operations (push and pop) take O(log N) time per operation, where N is the number of cells. Thus, the total time complexity is O(h * w * log(h * w)), which is feasible for the given constraints (h, w ≤ 500).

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
    
    dr = [0, 1, 0, -1]
    dc = [1, 0, -1, 0]
    
    while heap:
        cost, r, c = heapq.heappop(heap)
        if cost != dist[r][c]:
            continue
        for i in range(4):
            nr = r + dr[i]
            nc = c + dc[i]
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
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the grid dimensions (h, w), followed by h lines of w integers each representing the toll grid.
2. **Initialization**: The distance matrix `dist` is initialized with a large value (INF) except for the start cell (0, 0), which is set to its toll value. A min-heap is initialized with the start cell's cost and coordinates.
3. **Dijkstra's Algorithm**:
   - **Processing Cells**: The algorithm repeatedly extracts the cell with the smallest current cost from the heap. If the extracted cost does not match the current best cost in `dist`, it is skipped (indicating an outdated entry).
   - **Exploring Neighbors**: For each valid adjacent cell (up, down, left, right), the algorithm calculates the new cost to reach that cell. If this cost is better than the stored cost, it updates `dist` and pushes the new cost into the heap.
4. **Output**: After processing all relevant cells, the minimum cost to reach the bottom-right cell (h-1, w-1) is printed from the `dist` matrix.

This approach efficiently computes the minimum toll path by leveraging Dijkstra's algorithm, ensuring optimal performance even for large grids.