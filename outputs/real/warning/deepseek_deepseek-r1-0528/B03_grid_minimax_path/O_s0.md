
To solve this problem, we need to find the minimum cost path from the top-left corner to the bottom-right corner of a grid where each cell has a non-negative height. The cost of the path is the sum of the heights of all cells traversed, including the start and end cells. The movement is restricted to adjacent cells (up, down, left, right).

### Approach
1. **Problem Analysis**: The problem is a classic shortest path problem in a grid with non-negative weights. The goal is to find the path with the minimum sum of weights (heights) from the start to the end cell. Given the constraints (grid size up to 500x500), an efficient algorithm like Dijkstra's is suitable.
2. **Dijkstra's Algorithm**: This algorithm efficiently finds the shortest path in a graph with non-negative edge weights. Here, each cell is a node, and edges exist between adjacent cells with weights equal to the height of the destination cell.
3. **Implementation**:
   - **Initialization**: Start at the top-left cell (0,0) with an initial cost equal to its height.
   - **Priority Queue**: Use a min-heap to always expand the least costly path next. The heap stores tuples of (current_cost, row, column).
   - **Distance Tracking**: Maintain a 2D array `dist` where `dist[r][c]` stores the minimum cost to reach cell (r, c).
   - **Processing Nodes**: For each cell popped from the heap, check if it's the destination. If so, output the cost. Otherwise, explore adjacent cells, updating their costs if a cheaper path is found and pushing them into the heap.
4. **Termination**: The algorithm terminates when the destination cell is popped from the heap, ensuring the minimal cost is found due to Dijkstra's properties.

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
    heap = [(grid[0][0], 0, 0)]
    
    directions = [(0,1), (1,0), (0,-1), (-1,0)]
    
    while heap:
        cost, r, c = heapq.heappop(heap)
        if r == h-1 and c == w-1:
            print(cost)
            break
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
    else:
        print(dist[h-1][w-1])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The grid dimensions and values are parsed into a 2D list.
2. **Initial Setup**: The distance matrix `dist` is initialized with a large value (INF) except for the starting cell (0,0), which is set to its own height. The priority queue starts with the initial cell.
3. **Processing Loop**: The loop processes each cell from the heap:
   - If the current cell is the destination (bottom-right), its cost is printed, and the loop breaks.
   - If the popped cost is outdated (doesn't match `dist[r][c]`), it is skipped.
   - For each adjacent cell, if moving to it results in a lower cost than currently recorded, the cost is updated, and the cell is pushed into the heap.
4. **Termination Handling**: If the loop completes without breaking (though unlikely per problem constraints), the destination's cost from `dist` is printed.

This approach efficiently computes the minimal path cost using Dijkstra's algorithm, leveraging a priority queue for optimal path expansion and early termination upon reaching the destination. The solution handles grid sizes up to 500x500 within feasible time complexity.