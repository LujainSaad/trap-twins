To solve the problem of finding the shortest path for a robot to deliver a package on a grid with walls, we can use the Breadth-First Search (BFS) algorithm. BFS is particularly suitable for this problem because it explores all possible paths level by level, ensuring that we find the shortest path in an unweighted grid.

Here's a complete Python program that implements this approach:

```python
from collections import deque
import sys

def bfs(start, end, grid, h, w):
    # Directions for moving up, down, left, right
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    # Queue for BFS
    queue = deque([start])
    # Distance dictionary to keep track of the number of moves
    distance = {start: 0}
    
    while queue:
        current = queue.popleft()
        
        # If we reached the end, return the distance
        if current == end:
            return distance[current]
        
        # Explore neighbors
        for d in directions:
            neighbor = (current[0] + d[0], current[1] + d[1])
            if (0 <= neighbor[0] < h and 0 <= neighbor[1] < w and
                neighbor not in distance and grid[neighbor[0]][neighbor[1]] == '.'):
                distance[neighbor] = distance[current] + 1
                queue.append(neighbor)
    
    # If we exhaust the queue without finding the end
    return -1

def main():
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read dimensions
    h, w = map(int, data[0].split())
    
    # Read the grid
    grid = [data[i + 1] for i in range(h)]
    
    # Define start and end points
    start = (0, 0)
    end = (h - 1, w - 1)
    
    # Perform BFS to find the minimum moves
    result = bfs(start, end, grid, h, w)
    
    # Print the result
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Handling**: The program reads the entire input at once and splits it into lines. The first line contains the dimensions of the grid, and the subsequent lines represent the grid itself.

2. **BFS Function**: The `bfs` function implements the BFS algorithm:
   - It initializes a queue with the starting position and a dictionary to track the distance from the start to each cell.
   - It explores each cell's neighbors (up, down, left, right) and checks if they are within bounds, not visited, and free (i.e., not a wall).
   - If the end cell is reached, it returns the distance (number of moves).
   - If the queue is exhausted without reaching the end, it returns -1.

3. **Main Function**: The `main` function orchestrates reading input, calling the BFS function, and printing the result.

### Complexity:
- **Time Complexity**: O(h * w) in the worst case, as each cell is processed once.
- **Space Complexity**: O(h * w) for the queue and distance dictionary.

This solution efficiently finds the shortest path in the grid while adhering to the constraints provided.