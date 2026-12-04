To solve the problem of finding the shortest path for a robot on a grid with walls, we can utilize the Breadth-First Search (BFS) algorithm. BFS is particularly suitable for this type of problem because it explores all possible paths level by level, ensuring that we find the shortest path in an unweighted grid.

Here's a complete Python program that implements this solution:

```python
from collections import deque
import sys

def bfs(start, goal, grid, h, w):
    # Directions for moving up, down, left, right
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    # Queue for BFS
    queue = deque([start])
    # Distance dictionary to track the number of moves to each cell
    distance = {start: 0}
    
    while queue:
        current = queue.popleft()
        
        # If we reached the goal, return the distance
        if current == goal:
            return distance[current]
        
        # Explore neighbors
        for d in directions:
            neighbor = (current[0] + d[0], current[1] + d[1])
            # Check if the neighbor is within bounds and is free
            if (0 <= neighbor[0] < h and 0 <= neighbor[1] < w and
                grid[neighbor[0]][neighbor[1]] == '.' and
                neighbor not in distance):
                # Mark the neighbor as visited with the distance
                distance[neighbor] = distance[current] + 1
                queue.append(neighbor)
    
    # If we exhaust the queue without finding the goal
    return -1

def main():
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read dimensions
    h, w = map(int, data[0].split())
    
    # Read the grid
    grid = [data[i + 1] for i in range(h)]
    
    # Define start and goal positions
    start = (0, 0)
    goal = (h - 1, w - 1)
    
    # Perform BFS to find the minimum moves
    result = bfs(start, goal, grid, h, w)
    
    # Print the result
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Handling**: The program reads the entire input at once and splits it into lines. The first line contains the dimensions of the grid, and the subsequent lines represent the grid itself.

2. **BFS Function**: 
   - The BFS function initializes a queue and a distance dictionary to keep track of the number of moves taken to reach each cell.
   - It explores each cell's neighbors (up, down, left, right) and checks if they are within bounds and not walls.
   - If the goal cell is reached, it returns the number of moves taken to get there.

3. **Main Function**: 
   - It sets up the grid and calls the BFS function.
   - Finally, it prints the result, which is either the minimum number of moves or `-1` if the goal cannot be reached.

### Complexity:
- **Time Complexity**: O(h * w), where h is the number of rows and w is the number of columns. Each cell is processed at most once.
- **Space Complexity**: O(h * w) for storing the distance dictionary and the queue. 

This solution efficiently handles the constraints provided in the problem statement.