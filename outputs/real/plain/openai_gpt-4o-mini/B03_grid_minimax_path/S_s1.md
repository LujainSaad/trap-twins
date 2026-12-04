To solve the problem of finding the minimum toll for a courier traveling from the top-left to the bottom-right of a grid, we can use Dijkstra's algorithm. This algorithm is well-suited for finding the shortest path in a weighted graph, which in this case is represented by the grid where each cell has a toll cost.

Here's a complete Python program that implements this solution:

```python
import sys
import heapq

def min_toll(h, w, grid):
    # Directions for moving in the grid (right, down, left, up)
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    
    # Priority queue for Dijkstra's algorithm
    pq = []
    # Distance array initialized to infinity
    dist = [[float('inf')] * w for _ in range(h)]
    
    # Starting point
    dist[0][0] = grid[0][0]
    heapq.heappush(pq, (grid[0][0], 0, 0))  # (cost, row, col)
    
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
                new_cost = current_cost + grid[nr][nc]
                
                # If the new cost is less than the recorded cost, update and push to the queue
                if new_cost < dist[nr][nc]:
                    dist[nr][nc] = new_cost
                    heapq.heappush(pq, (new_cost, nr, nc))
    
    # If we exit the loop without returning, it means we didn't reach the target
    return dist[h-1][w-1]

def main():
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read dimensions
    h, w = map(int, data[0].split())
    
    # Read the grid
    grid = []
    for i in range(1, h + 1):
        grid.append(list(map(int, data[i].split())))
    
    # Calculate the minimum toll
    result = min_toll(h, w, grid)
    
    # Print the result
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Reading**: The program reads the dimensions of the grid and the toll costs for each block from standard input.

2. **Dijkstra's Algorithm**:
   - A priority queue (min-heap) is used to explore the grid based on the current minimum toll cost.
   - The `dist` array keeps track of the minimum toll cost to reach each block.
   - The algorithm starts from the top-left corner and explores all four possible directions (right, down, left, up).
   - For each valid neighbor, it calculates the new toll cost and updates the priority queue if this new cost is lower than any previously recorded cost.

3. **Output**: Once the bottom-right corner is reached, the program prints the minimum toll cost.

This approach efficiently finds the minimum toll using a priority queue, ensuring that we always expand the least costly path first, which is the essence of Dijkstra's algorithm.