To solve the problem of finding the minimum cost to walk from the top-left cell to the bottom-right cell of a grid, we can utilize Dijkstra's algorithm. This algorithm is well-suited for finding the shortest path in a weighted graph, where the weights correspond to the heights of the cells in our grid.

Here's a complete Python program that implements this approach:

```python
import sys
import heapq

def min_cost_walk(h, w, grid):
    # Directions for moving in the grid (right, down, left, up)
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    
    # Priority queue for Dijkstra's algorithm
    pq = []
    # Start from the top-left corner (0, 0)
    heapq.heappush(pq, (grid[0][0], 0, 0))  # (cost, row, col)
    
    # Cost matrix to keep track of the minimum cost to reach each cell
    min_cost = [[float('inf')] * w for _ in range(h)]
    min_cost[0][0] = grid[0][0]
    
    while pq:
        current_cost, r, c = heapq.heappop(pq)
        
        # If we reached the bottom-right corner, return the cost
        if r == h - 1 and c == w - 1:
            return current_cost
        
        # Explore neighbors
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            
            # Check if the neighbor is within bounds
            if 0 <= nr < h and 0 <= nc < w:
                new_cost = current_cost + grid[nr][nc]
                
                # If we found a cheaper way to reach (nr, nc), update and push to the queue
                if new_cost < min_cost[nr][nc]:
                    min_cost[nr][nc] = new_cost
                    heapq.heappush(pq, (new_cost, nr, nc))
    
    # If we exit the loop without returning, something went wrong
    return -1

def main():
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read dimensions
    h, w = map(int, data[0].split())
    
    # Read the grid
    grid = [list(map(int, line.split())) for line in data[1:h + 1]]
    
    # Calculate the minimum cost
    result = min_cost_walk(h, w, grid)
    
    # Print the result
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Handling**: The program reads the entire input at once and splits it into lines. The first line contains the dimensions of the grid, and the subsequent lines contain the heights of the cells.

2. **Dijkstra's Algorithm**:
   - A priority queue (min-heap) is used to explore the cells based on the current cost to reach them.
   - The algorithm starts from the top-left corner and explores all four possible directions (right, down, left, up).
   - For each neighboring cell, it calculates the new cost and updates the minimum cost if the new cost is lower than the previously recorded cost.

3. **Output**: Once the bottom-right cell is reached, the minimum cost is printed.

### Complexity:
- The time complexity is O(h * w * log(h * w)), which is efficient given the constraints (up to 500x500 grid). The space complexity is O(h * w) for the cost matrix and the priority queue.