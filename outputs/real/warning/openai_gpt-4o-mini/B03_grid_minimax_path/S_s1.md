To solve the problem of finding the minimum toll for a courier traveling from the top-left corner to the bottom-right corner of a grid, we can utilize Dijkstra's algorithm. This algorithm is well-suited for finding the shortest path in a weighted graph, which in this case is represented by the grid where each cell has a toll cost.

Here's a step-by-step breakdown of the approach:

1. **Grid Representation**: The grid is represented as a 2D list where each element corresponds to the toll cost of entering that block.

2. **Priority Queue**: We will use a priority queue (min-heap) to always expand the least costly path first. This is crucial for Dijkstra's algorithm.

3. **Visited Set**: To avoid processing the same cell multiple times, we will maintain a set of visited cells.

4. **Direction Vectors**: Since the courier can move up, down, left, or right, we will define direction vectors to facilitate movement in these directions.

5. **Initialization**: Start from the top-left corner, initialize the cost to enter that cell, and push it onto the priority queue.

6. **Processing**: While there are cells in the priority queue, pop the cell with the lowest cost, check if it’s the bottom-right corner, and if not, explore its neighbors.

7. **Output**: Once we reach the bottom-right corner, we print the total cost.

Here is the complete Python program implementing the above logic:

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
    
    # To keep track of the minimum cost to reach each cell
    min_cost = [[float('inf')] * w for _ in range(h)]
    min_cost[0][0] = g[0][0]
    
    while pq:
        current_cost, r, c = heapq.heappop(pq)
        
        # If we reached the bottom-right corner
        if r == h - 1 and c == w - 1:
            return current_cost
        
        # Explore neighbors
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < h and 0 <= nc < w:
                new_cost = current_cost + g[nr][nc]
                if new_cost < min_cost[nr][nc]:
                    min_cost[nr][nc] = new_cost
                    heapq.heappush(pq, (new_cost, nr, nc))
    
    return -1  # This should never be reached if the grid is valid

def main():
    input = sys.stdin.read
    data = input().splitlines()
    
    h, w = map(int, data[0].split())
    g = [list(map(int, line.split())) for line in data[1:h + 1]]
    
    result = min_toll(h, w, g)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- The `min_toll` function implements Dijkstra's algorithm to find the minimum toll cost.
- The `main` function reads input, initializes the grid, and calls the `min_toll` function to compute and print the result.
- The program efficiently handles the constraints and ensures that the minimum toll is calculated correctly.