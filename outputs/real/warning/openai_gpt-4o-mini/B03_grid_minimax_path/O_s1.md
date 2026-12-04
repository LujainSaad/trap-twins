To solve the problem of finding the minimum cost to walk from the top-left corner to the bottom-right corner of a grid, we can utilize Dijkstra's algorithm. This algorithm is well-suited for finding the shortest path in a weighted graph, where the weights correspond to the heights of the cells in the grid.

Here's a step-by-step breakdown of the approach:

1. **Model the Grid as a Graph**: Each cell in the grid can be treated as a node in a graph. The edges between nodes represent valid moves to adjacent cells (up, down, left, right).

2. **Use a Priority Queue**: We will use a priority queue (min-heap) to always expand the least costly path first. This is essential for Dijkstra's algorithm.

3. **Track Costs**: We will maintain a 2D list to keep track of the minimum cost to reach each cell. Initially, the cost to reach the starting cell (top-left) is its height, and all other cells are set to infinity.

4. **Process the Queue**: While there are cells in the queue, we will pop the cell with the lowest cost, explore its neighbors, and update their costs if a cheaper path is found.

5. **Termination**: The algorithm will terminate once we reach the bottom-right cell, at which point we can print the accumulated cost.

Here is the complete Python program implementing this approach:

```python
import sys
import heapq

def minimum_cost_walk(h, w, grid):
    # Directions for moving up, down, left, right
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    
    # Priority queue for Dijkstra's algorithm
    pq = []
    # Cost array initialized to infinity
    costs = [[float('inf')] * w for _ in range(h)]
    costs[0][0] = grid[0][0]
    
    # Start with the top-left corner
    heapq.heappush(pq, (grid[0][0], 0, 0))  # (cost, row, col)
    
    while pq:
        current_cost, r, c = heapq.heappop(pq)
        
        # If we reach the bottom-right corner, return the cost
        if r == h - 1 and c == w - 1:
            return current_cost
        
        # Explore neighbors
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            
            # Check if the new position is within bounds
            if 0 <= nr < h and 0 <= nc < w:
                new_cost = current_cost + grid[nr][nc]
                
                # If we found a cheaper way to reach (nr, nc), update and push to the queue
                if new_cost < costs[nr][nc]:
                    costs[nr][nc] = new_cost
                    heapq.heappush(pq, (new_cost, nr, nc))
    
    return costs[h - 1][w - 1]

def main():
    input = sys.stdin.read
    data = input().splitlines()
    
    h, w = map(int, data[0].split())
    grid = [list(map(int, line.split())) for line in data[1:h + 1]]
    
    result = minimum_cost_walk(h, w, grid)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read the input dimensions and the grid.
- We initialize a priority queue and a cost matrix.
- We implement Dijkstra's algorithm to find the minimum cost path from the top-left to the bottom-right corner of the grid.
- Finally, we print the minimum cost found.

This implementation efficiently handles the constraints given (up to 500x500 grid) and ensures that we find the optimal path with minimal computational overhead.