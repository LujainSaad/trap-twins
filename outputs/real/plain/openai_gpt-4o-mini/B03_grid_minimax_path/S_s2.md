To solve the problem of finding the minimum toll for a courier moving from the top-left corner to the bottom-right corner of a grid, we can use Dijkstra's algorithm. This algorithm is well-suited for finding the shortest path in a weighted graph, which in our case is represented by the grid where each cell has a toll cost.

Here's a complete Python program that implements this solution:

```python
import sys
import heapq

def min_toll(h, w, toll_grid):
    # Directions for moving up, down, left, right
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    
    # Priority queue for Dijkstra's algorithm
    pq = []
    # Distance array to store the minimum toll to reach each cell
    min_toll_cost = [[float('inf')] * w for _ in range(h)]
    
    # Starting point
    min_toll_cost[0][0] = toll_grid[0][0]
    heapq.heappush(pq, (toll_grid[0][0], 0, 0))  # (cost, row, column)
    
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
                new_cost = current_cost + toll_grid[nr][nc]
                
                # If the new cost is less than the previously recorded cost, update and push to the queue
                if new_cost < min_toll_cost[nr][nc]:
                    min_toll_cost[nr][nc] = new_cost
                    heapq.heappush(pq, (new_cost, nr, nc))
    
    # If we exit the loop without returning, it means we didn't reach the bottom-right corner
    return min_toll_cost[h - 1][w - 1]

def main():
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read dimensions
    h, w = map(int, data[0].split())
    
    # Read the toll grid
    toll_grid = [list(map(int, data[i + 1].split())) for i in range(h)]
    
    # Calculate the minimum toll
    result = min_toll(h, w, toll_grid)
    
    # Print the result
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
1. **Input Handling**: The program reads the dimensions of the grid and the toll costs from standard input.
2. **Dijkstra's Algorithm**:
   - A priority queue (min-heap) is used to always expand the least costly path first.
   - We maintain a `min_toll_cost` array to keep track of the minimum toll to reach each cell.
   - Starting from the top-left corner, we explore all four possible directions (up, down, left, right) and update the costs accordingly.
3. **Termination**: The algorithm stops when it reaches the bottom-right corner, at which point it returns the accumulated toll cost.

### Complexity:
- The time complexity is \(O(h \times w \log(h \times w))\) due to the priority queue operations, which is efficient given the constraints. The space complexity is \(O(h \times w)\) for storing the toll costs.