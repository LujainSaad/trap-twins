To solve the problem of finding the minimum cost path from the top-left corner to the bottom-right corner of a grid, we can utilize Dijkstra's algorithm. This algorithm is well-suited for finding the shortest path in a weighted graph, where the weights correspond to the heights of the cells in the grid.

Here's a step-by-step breakdown of the approach:

1. **Grid Representation**: We represent the grid as a 2D list where each cell contains its height.

2. **Priority Queue**: We will use a priority queue (min-heap) to always expand the least costly path first. This is crucial for Dijkstra's algorithm.

3. **Cost Tracking**: We maintain a 2D list to track the minimum cost to reach each cell. Initially, the cost to reach the starting cell (top-left) is its height, and all other cells are set to infinity.

4. **Movement Directions**: We can move up, down, left, or right, which corresponds to the four possible directions in the grid.

5. **Algorithm Execution**: We repeatedly extract the cell with the lowest cost from the priority queue, update the costs of its neighboring cells, and push them back into the queue if a cheaper path to them is found.

6. **Termination**: The algorithm terminates when we extract the bottom-right cell from the queue, at which point we can print the minimum cost.

Here is the complete Python program implementing this approach:

```python
import sys
import heapq

def min_cost_path(h, w, grid):
    # Directions for moving in the grid (right, down, left, up)
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    
    # Priority queue for Dijkstra's algorithm
    pq = []
    # Cost array initialized to infinity
    cost = [[float('inf')] * w for _ in range(h)]
    cost[0][0] = grid[0][0]
    
    # Start with the top-left corner
    heapq.heappush(pq, (grid[0][0], 0, 0))  # (cost, row, col)
    
    while pq:
        current_cost, r, c = heapq.heappop(pq)
        
        # If we reached the bottom-right corner, return the cost
        if r == h - 1 and c == w - 1:
            return current_cost
        
        # Explore neighbors
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < h and 0 <= nc < w:
                new_cost = current_cost + grid[nr][nc]
                if new_cost < cost[nr][nc]:
                    cost[nr][nc] = new_cost
                    heapq.heappush(pq, (new_cost, nr, nc))
    
    return cost[h-1][w-1]

def main():
    input = sys.stdin.read
    data = input().splitlines()
    
    h, w = map(int, data[0].split())
    grid = [list(map(int, line.split())) for line in data[1:h+1]]
    
    result = min_cost_path(h, w, grid)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- The `min_cost_path` function implements Dijkstra's algorithm to find the minimum cost path in the grid.
- The `main` function reads input, constructs the grid, and calls the `min_cost_path` function to compute and print the result.
- The program handles the constraints efficiently, ensuring that it can process the maximum input sizes within reasonable time limits.