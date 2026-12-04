To solve the problem of finding the minimum number of moves in a maze represented by a grid, we can use the Breadth-First Search (BFS) algorithm. BFS is particularly suitable for this problem because it explores all possible paths level by level, ensuring that we find the shortest path in an unweighted grid.

Here's a step-by-step breakdown of the approach:

1. **Input Reading**: We will read the dimensions of the maze and the maze itself.
2. **BFS Initialization**: We will use a queue to keep track of the current position and the number of moves taken to reach that position. We will also maintain a set to keep track of visited cells to avoid cycles.
3. **Exploration**: From each cell, we will explore its four possible neighbors (up, down, left, right). If a neighbor is within bounds, is free (i.e., not a wall), and has not been visited, we will add it to the queue.
4. **Termination**: If we reach the bottom-right cell, we will print the number of moves taken. If the queue is exhausted and we haven't reached the target, we will print `-1`.

Here is the complete Python program implementing the above logic:

```python
from collections import deque

def min_moves_in_maze(h, w, maze):
    # Directions for moving in the maze: right, down, left, up
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    
    # BFS initialization
    queue = deque([(0, 0, 0)])  # (row, column, moves)
    visited = set((0, 0))
    
    while queue:
        x, y, moves = queue.popleft()
        
        # Check if we reached the bottom-right corner
        if x == h - 1 and y == w - 1:
            return moves
        
        # Explore neighbors
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            # Check if the new position is within bounds and not a wall
            if 0 <= nx < h and 0 <= ny < w and (nx, ny) not in visited and maze[nx][ny] == '.':
                visited.add((nx, ny))
                queue.append((nx, ny, moves + 1))
    
    # If we exhaust the queue without finding the target
    return -1

# Read input
import sys
input = sys.stdin.read
data = input().splitlines()

h, w = map(int, data[0].split())
maze = [data[i + 1] for i in range(h)]

# Get the result and print it
result = min_moves_in_maze(h, w, maze)
print(result)
```

### Explanation of the Code:
- We define a function `min_moves_in_maze` that takes the height, width, and the maze as input.
- We initialize a queue for BFS and a set for visited cells.
- We process each cell in the queue, checking its neighbors and adding valid ones to the queue.
- If we reach the bottom-right corner, we return the number of moves. If the queue is exhausted without reaching it, we return `-1`.
- Finally, we read the input, call the function, and print the result.

This solution efficiently finds the minimum number of moves in the maze while adhering to the constraints provided.