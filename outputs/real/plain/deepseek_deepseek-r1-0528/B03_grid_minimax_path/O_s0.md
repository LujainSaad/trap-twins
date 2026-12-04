To solve this problem, we need to find the minimum cost path from the top-left cell to the bottom-right cell in a grid where each cell has a non-negative height. The cost of the path is the sum of the heights of all cells traversed, including the start and end cells. The solution involves using Dijkstra's algorithm to efficiently explore the grid and find the path with the minimum cost.

### Approach
1. **Problem Analysis**: The problem is modeled as a graph where each cell is a node, and edges exist between adjacent cells (up, down, left, right). The weight of moving from one cell to another is the height of the destination cell. The goal is to find the path from the start (0, 0) to the end (h-1, w-1) with the minimum total weight.

2. **Dijkstra's Algorithm**: This algorithm is suitable because it efficiently finds the shortest path in a graph with non-negative edge weights. We use a priority queue (min-heap) to always expand the least costly path first. 

3. **Initialization**: 
   - Read the grid dimensions and the grid itself.
   - Initialize a distance matrix with a large value (infinity) to represent initially unreachable cells.
   - Set the starting cell's distance to its own height.
   - Push the starting cell into the priority queue.

4. **Processing**:
   - While the priority queue is not empty, pop the cell with the smallest current cost.
   - If this cell is the destination, break out of the loop as we have found the minimum cost.
   - For each adjacent cell, calculate the new cost (current cost plus the adjacent cell's height). If this new cost is better than the previously recorded cost, update the distance and push the adjacent cell into the priority queue.

5. **Output**: After processing, the distance to the destination cell (h-1, w-1) will hold the minimum cost path sum, which is printed as the result.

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
    pq = []
    heapq.heappush(pq, (grid[0][0], 0, 0))
    
    dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    
    while pq:
        cost, i, j = heapq.heappop(pq)
        if cost != dist[i][j]:
            continue
        if i == h-1 and j == w-1:
            break
        for dx, dy in dirs:
            ni, nj = i + dx, j + dy
            if 0 <= ni < h and 0 <= nj < w:
                new_cost = cost + grid[ni][nj]
                if new_cost < dist[ni][nj]:
                    dist[ni][nj] = new_cost
                    heapq.heappush(pq, (new_cost, ni, nj))
                    
    print(dist[h-1][w-1])

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The grid dimensions (h, w) are parsed first, followed by the grid values.
2. **Initial Setup**: The distance matrix `dist` is initialized with a large value (INF) to represent initially unreachable cells. The starting cell (0, 0) is set to its own height, and this cell is pushed into the priority queue.
3. **Priority Queue Processing**: The algorithm processes each cell by popping the smallest cost cell from the queue. If the popped cell is the destination, the loop breaks early. For each adjacent cell, the new cost is calculated. If it improves the known distance, the distance is updated, and the cell is pushed into the queue.
4. **Output Result**: After processing, the distance to the destination cell (h-1, w-1) is printed, which holds the minimum path cost.

This approach efficiently explores the grid using Dijkstra's algorithm, ensuring the shortest path is found in optimal time, leveraging a priority queue for greedy path expansion. The complexity is O(h*w*log(h*w)) due to the priority queue operations.