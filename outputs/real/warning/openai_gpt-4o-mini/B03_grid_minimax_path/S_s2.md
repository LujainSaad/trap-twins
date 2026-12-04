To solve the problem of finding the minimum toll cost for a courier traveling from the top-left corner to the bottom-right corner of a grid, we can utilize Dijkstra's algorithm. This algorithm is well-suited for finding the shortest path in a weighted graph, which in this case is represented by the grid where each cell has a toll cost.

Here's a step-by-step breakdown of the approach:

1. **Input Parsing**: Read the dimensions of the grid and the toll costs for each block.
2. **Priority Queue**: Use a priority queue (min-heap) to always expand the least costly path first.
3. **Visited Set**: Maintain a set to keep track of visited blocks to avoid processing them multiple times.
4. **Direction Vectors**: Define the possible movements (up, down, left, right) to navigate through the grid.
5. **Cost Calculation**: For each block, calculate the total cost to reach its neighbors and push them into the priority queue if they haven't been visited yet.
6. **Termination**: The algorithm stops when we reach the bottom-right corner, at which point we print the total toll cost.

Here's the complete Python program implementing the above logic:

```python
import sys
import heapq

def min_toll(h, w, g):
    # Directions for moving up, down, left, right
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    
    # Priority queue for Dijkstra's algorithm
    pq = []
    # Start with the top-left corner (0, 0)
    heapq.heappush(pq, (g[0][0], 0, 0))  # (cost, row, column)
    
    # Visited set to keep track of visited blocks
    visited = set()
    
    while pq:
        current_cost, r, c = heapq.heappop(pq)
        
        # If we reach the bottom-right corner, return the cost
        if r == h - 1 and c == w - 1:
            return current_cost
        
        # If already visited, skip this block
        if (r, c) in visited:
            continue
        
        # Mark the current block as visited
        visited.add((r, c))
        
        # Explore neighbors
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < h and 0 <= nc < w and (nr, nc) not in visited:
                # Push the new cost to reach the neighbor
                heapq.heappush(pq, (current_cost + g[nr][nc], nr, nc))

def main():
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read h and w
    h, w = map(int, data[0].split())
    
    # Read the grid
    g = [list(map(int, line.split())) for line in data[1:h + 1]]
    
    # Calculate the minimum toll
    result = min_toll(h, w, g)
    
    # Print the result
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read the input dimensions and the grid of toll costs.
- We initialize a priority queue with the starting position and its cost.
- We use a while loop to process the queue until we find the minimum cost to reach the bottom-right corner.
- For each cell processed, we check its neighbors and add them to the queue if they haven't been visited.
- The result is printed once we reach the destination.

This approach efficiently finds the minimum toll cost using Dijkstra's algorithm, ensuring that we handle the constraints effectively.