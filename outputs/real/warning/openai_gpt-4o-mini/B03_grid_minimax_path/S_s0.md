To solve the problem of finding the minimum toll cost for a courier moving from the top-left corner to the bottom-right corner of a grid, we can use Dijkstra's algorithm. This algorithm is well-suited for finding the shortest path in a weighted graph, which is analogous to our grid where each cell has a toll cost.

Here's a step-by-step breakdown of the approach:

1. **Grid Representation**: The grid is represented as a 2D list where each element corresponds to the toll cost of entering that block.

2. **Priority Queue**: We will use a priority queue (min-heap) to always expand the least costly path first. This is crucial for efficiently finding the minimum toll.

3. **Visited Set**: To avoid processing the same cell multiple times, we maintain a set of visited cells.

4. **Movement Directions**: The courier can move up, down, left, or right, which corresponds to the four possible directions in the grid.

5. **Initialization**: Start from the top-left corner, add its cost to the priority queue, and initialize the minimum cost to reach each cell.

6. **Processing the Queue**: Continuously extract the cell with the lowest cost from the queue, and for each of its neighbors, calculate the new cost. If this new cost is lower than any previously recorded cost for that neighbor, update it and add the neighbor to the queue.

7. **Termination**: The process continues until we reach the bottom-right corner, at which point we can print the minimum toll cost.

Here is the complete Python program implementing this approach:

```python
import sys
import heapq

def min_toll(h, w, g):
    # Directions for moving in the grid (right, down, left, up)
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    
    # Priority queue for Dijkstra's algorithm
    pq = []
    # Start from the top-left corner (0, 0)
    heapq.heappush(pq, (g[0][0], 0, 0))  # (cost, row, col)
    
    # Minimum cost to reach each cell
    min_cost = [[float('inf')] * w for _ in range(h)]
    min_cost[0][0] = g[0][0]
    
    while pq:
        current_cost, r, c = heapq.heappop(pq)
        
        # If we reached the bottom-right corner, return the cost
        if r == h - 1 and c == w - 1:
            return current_cost
        
        # Explore neighbors
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            
            # Check if the new position is within bounds
            if 0 <= nr < h and 0 <= nc < w:
                new_cost = current_cost + g[nr][nc]
                
                # If the new cost is cheaper, update and push to the queue
                if new_cost < min_cost[nr][nc]:
                    min_cost[nr][nc] = new_cost
                    heapq.heappush(pq, (new_cost, nr, nc))
    
    return -1  # Should never reach here if input is valid

def main():
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read dimensions
    h, w = map(int, data[0].split())
    
    # Read the grid
    g = [list(map(int, line.split())) for line in data[1:h + 1]]
    
    # Get the minimum toll
    result = min_toll(h, w, g)
    
    # Print the result
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read the input dimensions and the grid toll costs.
- We implement the `min_toll` function using Dijkstra's algorithm to compute the minimum toll cost.
- The main function orchestrates reading input and invoking the toll calculation, then prints the result.

This solution efficiently computes the minimum toll using a priority queue and handles the constraints provided in the problem statement.