To solve this problem, we need to find the minimum cost path from the top-left cell to the bottom-right cell in a grid where each cell has a non-negative height. The cost of the path is the sum of the heights of all cells traversed, including the start and end cells. The movement is restricted to adjacent cells (up, down, left, right).

### Approach
1. **Problem Analysis**: The problem is essentially a shortest path problem in a grid with weighted cells. The weights are the heights of the cells, and the goal is to find the path from the start (0, 0) to the destination (h-1, w-1) with the minimum sum of weights.
2. **Algorithm Selection**: Given the non-negative weights, Dijkstra's algorithm is suitable for this problem. Dijkstra's algorithm efficiently finds the shortest path in a graph with non-negative edges by always expanding the least costly node first.
3. **Optimization**: To handle the grid efficiently, we use a priority queue (min-heap) to process cells in order of increasing path cost. This ensures that the first time we reach the destination, we have the minimum cost path.
4. **Complexity Analysis**: The grid has \( h \times w \) cells. Each cell can be processed up to four times (once per neighbor), leading to \( O(4 \times h \times w) \) operations. With each heap operation taking \( O(\log(h \times w)) \) time, the total time complexity is \( O(h \times w \times \log(h \times w)) \), which is feasible for the given constraints (h, w ≤ 500).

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

    if h == 0 or w == 0:
        print(0)
        return

    INF = 10**18
    dist = [[INF] * w for _ in range(h)]
    dist[0][0] = grid[0][0]
    heap = []
    heapq.heappush(heap, (grid[0][0], 0, 0))
    visited = [[False] * w for _ in range(h)]
    
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    
    while heap:
        cost, i, j = heapq.heappop(heap)
        if visited[i][j]:
            continue
        visited[i][j] = True
        if i == h-1 and j == w-1:
            print(cost)
            return
            
        for dx, dy in directions:
            ni, nj = i + dx, j + dy
            if 0 <= ni < h and 0 <= nj < w and not visited[ni][nj]:
                new_cost = cost + grid[ni][nj]
                if new_cost < dist[ni][nj]:
                    dist[ni][nj] = new_cost
                    heapq.heappush(heap, (new_cost, ni, nj))
    
    print(dist[h-1][w-1])

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The grid dimensions and values are parsed from the input data.
2. **Initialization**: A distance matrix `dist` is initialized to a large value (infinity) except for the starting cell (0, 0), which is set to its own height. A priority queue (min-heap) is initialized with the starting cell.
3. **Dijkstra's Algorithm**: The algorithm processes each cell by popping the smallest cost cell from the heap. If the destination cell (h-1, w-1) is popped, its cost is printed as the result.
4. **Neighbor Processing**: For each cell, its adjacent cells (up, down, left, right) are checked. If moving to a neighbor results in a lower cost than previously recorded, the cost is updated, and the neighbor is pushed into the heap.
5. **Termination**: The loop terminates when the destination is reached, ensuring the minimum cost path is found efficiently due to the properties of Dijkstra's algorithm with non-negative weights.

This approach efficiently computes the minimum cost path by leveraging Dijkstra's algorithm and a priority queue, ensuring optimal performance for the given problem constraints.