To solve this problem, we need to find the minimum cost path from the top-left cell (0,0) to the bottom-right cell (h-1, w-1) in a grid where each cell has a non-negative height. The cost of the path is the sum of the heights of all cells visited along the path. 

### Approach
1. **Problem Analysis**: The problem is essentially finding the shortest path in a grid where moving to adjacent cells (up, down, left, right) incurs a cost equal to the height of the destination cell. The starting cell's height is included in the total cost.
2. **Intuition**: Given that all heights are non-negative, Dijkstra's algorithm is suitable for finding the minimum cost path. Each cell in the grid is treated as a node, and edges exist between adjacent cells with weights corresponding to the destination cell's height.
3. **Algorithm Selection**: Dijkstra's algorithm efficiently finds the shortest path in a graph with non-negative edge weights. Using a priority queue (min-heap), we process nodes in order of increasing path cost, ensuring the first time we reach the destination node, we have the minimum cost.
4. **Optimization**: To handle large grids (up to 500x500), we use a min-heap to process nodes efficiently. The algorithm terminates early upon processing the destination node, leveraging Dijkstra's property that the first visit to the destination node is via the shortest path.

### Solution Code
```python
import heapq
import sys

def main():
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
    
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    
    while heap:
        cost, r, c = heapq.heappop(heap)
        if r == h-1 and c == w-1:
            print(cost)
            return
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
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are grid dimensions `h` (rows) and `w` (columns). Subsequent values form the grid.
2. **Initialization**: A distance matrix `dist` is initialized with a large value (infinity) to represent initially unreachable cells. The starting cell (0,0) is set to its own height.
3. **Priority Queue**: A min-heap is initialized with the starting cell's cost and coordinates. The heap processes cells in order of increasing path cost.
4. **Processing Cells**: For each cell processed, if it's the destination, the cost is printed, and the program exits. Otherwise, adjacent cells are checked. If moving to an adjacent cell results in a lower cost, the distance is updated, and the cell is added to the heap.
5. **Termination**: The algorithm ensures the destination cell is processed as soon as its minimum cost is found, leveraging Dijkstra's algorithm properties for efficiency. If the heap is exhausted without processing the destination, the distance matrix value for the destination is printed as a fallback. 

This approach efficiently computes the minimum cost path using Dijkstra's algorithm, optimized for grid traversal with early termination upon reaching the destination.