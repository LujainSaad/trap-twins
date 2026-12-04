To solve this problem, we need to find the minimum total toll a courier has to pay when moving from the top-left corner to the bottom-right corner of a grid. The courier can only move to adjacent blocks (up, down, left, or right), and each time they enter a block, they pay the toll associated with that block. The goal is to minimize the sum of all tolls paid along the path, including the starting and ending blocks.

### Approach
1. **Problem Analysis**: The problem can be modeled as finding the shortest path in a grid where each cell has a non-negative toll. The courier starts at (0, 0) and must reach (h-1, w-1), moving only to adjacent cells. The total toll is the sum of tolls of all visited cells.
2. **Algorithm Selection**: Given that the tolls are non-negative, Dijkstra's algorithm is suitable for finding the minimum toll path. Dijkstra's algorithm efficiently finds the shortest path in a graph with non-negative weights by processing nodes in order of increasing path cost.
3. **Implementation Details**:
   - **Initialization**: Read the grid dimensions and the grid itself. Initialize a distance matrix `dist` with infinity (a very large number) to represent initially unreachable cells. The starting cell (0, 0) has a distance equal to its toll.
   - **Priority Queue**: Use a min-heap (priority queue) to process cells in order of increasing total toll. The heap stores tuples `(toll, row, column)`.
   - **Processing Nodes**: For each cell popped from the heap, if it's the destination, output its toll and exit. Otherwise, check its neighbors. For each neighbor, if a lower toll path is found, update the neighbor's distance and push it into the heap.
   - **Termination**: The algorithm terminates when the destination cell is popped from the heap, ensuring the minimal toll path is found.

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
    
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    
    while heap:
        d, i, j = heapq.heappop(heap)
        if i == h-1 and j == w-1:
            print(d)
            return
        if d != dist[i][j]:
            continue
        for dx, dy in directions:
            ni, nj = i + dx, j + dy
            if 0 <= ni < h and 0 <= nj < w:
                new_cost = d + grid[ni][nj]
                if new_cost < dist[ni][nj]:
                    dist[ni][nj] = new_cost
                    heapq.heappush(heap, (new_cost, ni, nj))
                    
    print(dist[h-1][w-1])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the grid dimensions `h` (rows) and `w` (columns). The subsequent values form the grid itself.
2. **Initial Setup**: The distance matrix `dist` is initialized with a very large number (INF) to represent initially unreachable cells. The starting cell (0, 0) is set to its toll value.
3. **Priority Queue**: A min-heap is initialized with the starting cell's toll and coordinates. The heap ensures that the cell with the smallest current toll is processed next.
4. **Processing Cells**: For each cell processed:
   - If it's the destination cell (h-1, w-1), the toll is printed and the program exits.
   - If the cell's toll in the heap is outdated (due to a better path found later), it is skipped.
   - Each adjacent cell is checked. If moving to an adjacent cell results in a lower toll than previously recorded, the distance matrix is updated, and the cell is added to the heap.
5. **Termination**: The loop exits when the destination cell is processed, printing its toll. If the loop completes without processing the destination (though unlikely given the problem constraints), the destination's toll from the distance matrix is printed.

This approach efficiently finds the minimal toll path using Dijkstra's algorithm, leveraging a priority queue for optimal performance. The solution handles grids up to 500x500 efficiently, processing each cell and its neighbors in logarithmic time relative to the heap size.