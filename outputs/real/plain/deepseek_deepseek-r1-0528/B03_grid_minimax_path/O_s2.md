To solve this problem, we need to find the minimum cost path from the top-left corner to the bottom-right corner of a grid where each cell has a non-negative height. The cost of the path is the sum of the heights of all cells visited along the path. 

### Approach
1. **Problem Analysis**: The problem is a classic shortest path problem in a grid with non-negative weights. The goal is to find the path from the start (0, 0) to the destination (h-1, w-1) with the minimum sum of weights (heights). Given the constraints (grid size up to 500x500), an efficient algorithm like Dijkstra's is suitable.
2. **Dijkstra's Algorithm**: This algorithm efficiently finds the shortest path in a graph with non-negative edge weights. Here, each cell is a node, and edges exist between adjacent cells (up, down, left, right). The cost to move to a neighboring cell is the height of that cell.
3. **Implementation**:
   - **Initialization**: Read the grid dimensions and the grid itself. Initialize a distance matrix `dist` with a large value (infinity) except for the start cell (0, 0), which is set to its own height.
   - **Priority Queue**: Use a min-heap to always expand the least costly path first. The heap stores tuples `(cost, row, column)`.
   - **Processing Nodes**: For each node popped from the heap, if it's the destination, break early. Otherwise, check its neighbors. For each neighbor, if a cheaper path is found, update the distance and push the neighbor into the heap.
4. **Termination**: Once the destination node is processed (popped from the heap), its distance is the minimum cost path. Output this distance.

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
        
    dist = [[10**18] * w for _ in range(h)]
    dist[0][0] = grid[0][0]
    
    heap = []
    heapq.heappush(heap, (grid[0][0], 0, 0))
    
    dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    
    while heap:
        cost, r, c = heapq.heappop(heap)
        if cost != dist[r][c]:
            continue
        if r == h-1 and c == w-1:
            break
        for dr, dc in dirs:
            nr = r + dr
            nc = c + dc
            if 0 <= nr < h and 0 <= nc < w:
                ncost = cost + grid[nr][nc]
                if ncost < dist[nr][nc]:
                    dist[nr][nc] = ncost
                    heapq.heappush(heap, (ncost, nr, nc))
                    
    print(dist[h-1][w-1])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are grid dimensions `h` (rows) and `w` (columns). The subsequent values form the grid.
2. **Distance Initialization**: A 2D array `dist` is initialized with a large value (10^18) to represent infinity. The starting cell (0, 0) is set to its own height.
3. **Priority Queue Setup**: The heap starts with the initial cell (0, 0) and its cost (the cell's height).
4. **Processing Loop**:
   - The loop processes nodes in order of increasing cost. If a node's stored cost doesn't match the current cost (indicating it was updated), it is skipped.
   - If the destination node (h-1, w-1) is reached, the loop breaks early.
   - For each neighbor (up, down, left, right), if moving to it results in a cheaper path, the neighbor's distance is updated, and it is added to the heap.
5. **Output**: After processing, the distance to the destination (h-1, w-1) is printed, which is the minimum path cost.

This approach efficiently computes the minimum cost path using Dijkstra's algorithm, leveraging a priority queue to handle node expansion in optimal order, ensuring correctness and performance within problem constraints.