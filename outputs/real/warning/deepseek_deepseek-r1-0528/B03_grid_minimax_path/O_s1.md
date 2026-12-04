To solve this problem, we need to find the minimum cost path from the top-left corner to the bottom-right corner of a grid where each cell has a non-negative height. The cost of the path is the sum of the heights of all cells traversed, including the start and end cells. 

### Approach
1. **Problem Analysis**: The problem is essentially finding the shortest path in a grid where the cost of moving from one cell to an adjacent cell (up, down, left, right) is the height of the destination cell. The challenge is to efficiently compute this minimum cost path given the constraints (grid size up to 500x500).

2. **Intuition**: Given that all heights are non-negative, Dijkstra's algorithm is suitable here. Dijkstra's algorithm efficiently finds the shortest path in a graph with non-negative edge weights. Each cell in the grid is treated as a node, and edges exist between adjacent cells with weights equal to the height of the neighboring cell.

3. **Algorithm Selection**: 
   - **Priority Queue (Min-Heap)**: Used to always expand the least costly path first.
   - **Distance Matrix**: Tracks the minimum cost to reach each cell from the start cell. Initialized to a large value (infinity) except for the start cell, which is set to its own height.
   - **Processing Nodes**: For each cell popped from the heap, if it's the destination, we immediately return its cost. Otherwise, we explore its neighbors, updating their costs if a cheaper path is found and pushing them into the heap.

4. **Complexity Analysis**: 
   - **Time Complexity**: O(h * w * log(h * w)), where h and w are the grid dimensions. Each cell is processed once, and heap operations take logarithmic time relative to the number of cells.
   - **Space Complexity**: O(h * w) for storing the distance matrix and the heap.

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
    
    ans = INF
    while heap:
        cost, i, j = heapq.heappop(heap)
        if i == h-1 and j == w-1:
            ans = cost
            break
        if cost != dist[i][j]:
            continue
        directions = [(0,1), (1,0), (0,-1), (-1,0)]
        for dx, dy in directions:
            ni = i + dx
            nj = j + dy
            if ni < 0 or ni >= h or nj < 0 or nj >= w:
                continue
            new_cost = cost + grid[ni][nj]
            if new_cost < dist[ni][nj]:
                dist[ni][nj] = new_cost
                heapq.heappush(heap, (new_cost, ni, nj))
                
    print(ans)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the grid dimensions (h rows and w columns), followed by the grid data.
2. **Initialization**: 
   - A distance matrix `dist` is initialized with a large value (infinity) to represent initially unreachable cells.
   - The start cell (0,0) is set to its own height, and this cell is pushed into a min-heap.
3. **Dijkstra's Algorithm**:
   - The heap processes cells in order of increasing cost. For each cell, if it's the destination (bottom-right), the cost is recorded and the loop breaks.
   - For each neighboring cell, if moving to it results in a lower cost than previously recorded, the distance is updated, and the neighbor is pushed into the heap.
4. **Output**: The minimum cost to reach the destination is printed. If the destination is unreachable (though the problem guarantees connectivity), the initial large value (infinity) would be printed, but the problem ensures the grid is connected.

This approach efficiently computes the minimum cost path using Dijkstra's algorithm, leveraging a priority queue to explore the least costly paths first, ensuring optimal performance even for large grids.