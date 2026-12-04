To solve the problem of finding the minimum cost to walk from the top-left corner to the bottom-right corner of a grid, we can use Dijkstra's algorithm. This algorithm is well-suited for finding the shortest path in a weighted graph, where the weights correspond to the heights of the cells in the grid.

Here's a complete Python program that implements this approach:

```python
import sys
import heapq

def minimum_cost(h, w, grid):
    # Directions for moving in the grid (right, down, left, up)
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    
    # Priority queue for Dijkstra's algorithm
    pq = []
    # Distance array to keep track of the minimum cost to reach each cell
    dist = [[float('inf')] * w for _ in range(h)]
    
    # Start from the top-left corner
    dist[0][0] = grid[0][0]
    heapq.heappush(pq, (grid[0][0], 0, 0))  # (cost, row, column)
    
    while pq:
        current_cost, x, y = heapq.heappop(pq)
        
        # If we reach the bottom-right corner, return the cost
        if x == h - 1 and y == w - 1:
            return current_cost
        
        # Explore neighbors
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            # Check if the neighbor is within bounds
            if 0 <= nx < h and 0 <= ny < w:
                new_cost = current_cost + grid[nx][ny]
                
                # If we found a cheaper way to reach (nx, ny), update and push to the queue
                if new_cost < dist[nx][ny]:
                    dist[nx][ny] = new_cost
                    heapq.heappush(pq, (new_cost, nx, ny))
    
    return dist[h - 1][w - 1]

def main():
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read dimensions
    h, w = map(int, data[0].split())
    
    # Read the grid
    grid = [list(map(int, line.split())) for line in data[1:h + 1]]
    
    # Calculate the minimum cost
    result = minimum_cost(h, w, grid)
    
    # Print the result
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
1. **Input Handling**: The program reads the dimensions of the grid and the grid itself from standard input.
2. **Dijkstra's Algorithm**:
   - We use a priority queue (min-heap) to always expand the least costly path first.
   - We maintain a distance array `dist` to track the minimum cost to reach each cell.
   - Starting from the top-left corner, we explore all four possible directions (right, down, left, up).
   - For each neighbor, if moving to that neighbor results in a lower cost than previously recorded, we update the cost and push the new state onto the priority queue.
3. **Termination**: The algorithm continues until we pop the bottom-right corner from the priority queue, at which point we print the accumulated cost.

This implementation efficiently finds the minimum cost path in a grid with the constraints provided.