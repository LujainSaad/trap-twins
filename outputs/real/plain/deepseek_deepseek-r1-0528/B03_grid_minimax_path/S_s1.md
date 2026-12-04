To solve this problem, we need to find the minimum toll a courier has to pay when traveling from the top-left corner to the bottom-right corner of a grid, moving only to adjacent blocks (up, down, left, or right). The toll for each block is paid when the courier enters it, including the starting block. 

### Approach
1. **Problem Analysis**: The problem is essentially finding the shortest path in a grid where each cell has a non-negative toll. The courier starts at (0, 0) and must reach (h-1, w-1), moving only to adjacent cells. The total toll is the sum of the tolls of all cells visited along the path.
2. **Algorithm Selection**: Dijkstra's algorithm is suitable here because it efficiently finds the shortest path in a graph with non-negative edge weights. Each cell in the grid is treated as a node, and moving to an adjacent cell is an edge with a weight equal to the toll of the destination cell.
3. **Implementation**:
   - **Initialization**: Read the grid dimensions and the grid itself. Initialize a distance matrix with a large value (infinity) to represent initially unreachable cells, except for the starting cell (0, 0) which has a distance equal to its toll.
   - **Priority Queue**: Use a min-heap to process cells in order of increasing total toll. The heap starts with the initial cell (0, 0).
   - **Processing Cells**: For each cell popped from the heap, if it's the destination, output its toll and exit. Otherwise, check its neighbors. For each neighbor, if a shorter path is found (current cell's toll plus neighbor's toll), update the neighbor's distance and push it into the heap.
4. **Complexity Analysis**: The algorithm processes each cell at most once for each of its four neighbors. With a grid of size h x w, the time complexity is O(h * w * log(h * w)) due to heap operations, which is efficient for the given constraints (h, w ≤ 500).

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
    
    if h == 1 and w == 1:
        print(grid[0][0])
        return
        
    heap = []
    heapq.heappush(heap, (grid[0][0], 0, 0))
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    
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
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the grid dimensions (h, w), followed by h lines of w integers each representing the toll grid.
2. **Initial Setup**: The distance matrix `dist` is initialized with a large value (INF) to denote unvisited cells. The starting cell (0, 0) is set to its own toll value.
3. **Special Case Handling**: If the grid is 1x1, the solution is simply the toll of that single cell.
4. **Priority Queue Processing**: The min-heap starts with the initial cell. For each cell processed, if it's the destination, its toll is printed. Otherwise, neighbors are checked. If moving to a neighbor results in a lower toll, the neighbor's distance is updated, and it's added to the heap.
5. **Termination**: The loop exits when the destination is reached, printing the minimum toll. If the heap empties without processing the destination (though the problem guarantees reachability), the destination's distance is printed as a fallback.

This approach efficiently computes the minimum toll path using Dijkstra's algorithm, leveraging a priority queue to explore the most promising paths first.