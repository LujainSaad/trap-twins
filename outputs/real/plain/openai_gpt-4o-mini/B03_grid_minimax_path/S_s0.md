To solve the problem of finding the minimum toll a courier must pay to traverse from the top-left to the bottom-right of a grid, we can use Dijkstra's algorithm. This algorithm is well-suited for finding the shortest path in a weighted graph, which in this case is represented by the grid where each cell has a toll cost.

Here's a complete Python program that implements this solution:

```python
import sys
import heapq

def min_toll(h, w, grid):
    # Directions for moving up, down, left, right
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    
    # Priority queue for Dijkstra's algorithm
    pq = []
    # Start from the top-left corner (0, 0)
    heapq.heappush(pq, (grid[0][0], 0, 0))  # (current toll, row, column)
    
    # Minimum toll to reach each cell
    min_toll = [[float('inf')] * w for _ in range(h)]
    min_toll[0][0] = grid[0][0]
    
    while pq:
        current_toll, r, c = heapq.heappop(pq)
        
        # If we reached the bottom-right corner, return the toll
        if r == h - 1 and c == w - 1:
            return current_toll
        
        # Explore neighbors
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            
            # Check if the new position is within bounds
            if 0 <= nr < h and 0 <= nc < w:
                new_toll = current_toll + grid[nr][nc]
                
                # If we found a cheaper way to reach (nr, nc), update and push to the queue
                if new_toll < min_toll[nr][nc]:
                    min_toll[nr][nc] = new_toll
                    heapq.heappush(pq, (new_toll, nr, nc))
    
    return -1  # This should never be reached if the input is valid

def main():
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read dimensions
    h, w = map(int, data[0].split())
    
    # Read the grid
    grid = [list(map(int, data[i + 1].split())) for i in range(h)]
    
    # Calculate the minimum toll
    result = min_toll(h, w, grid)
    
    # Print the result
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
1. **Input Handling**: The program reads the dimensions of the grid and the toll costs for each block.
2. **Dijkstra's Algorithm**:
   - We use a priority queue (min-heap) to always expand the least costly path first.
   - We maintain a `min_toll` matrix to keep track of the minimum toll needed to reach each cell.
   - For each cell, we explore its neighbors (up, down, left, right) and update their tolls if we find a cheaper path.
3. **Output**: Once we reach the bottom-right corner, we print the total toll.

### Complexity:
- Time Complexity: O(h * w * log(h * w)), where h is the height and w is the width of the grid, due to the priority queue operations.
- Space Complexity: O(h * w) for storing the minimum tolls and the grid.

This approach efficiently finds the minimum toll for the courier's journey across the grid.