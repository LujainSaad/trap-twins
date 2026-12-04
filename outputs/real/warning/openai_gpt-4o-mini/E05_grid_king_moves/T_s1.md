To solve the problem of finding the minimum number of moves in a maze represented by a grid, we can use the Breadth-First Search (BFS) algorithm. BFS is particularly suitable for this problem because it explores all possible moves level by level, ensuring that we find the shortest path in an unweighted grid.

Here's a step-by-step breakdown of the approach:

1. **Input Reading**: We will read the dimensions of the maze and the maze itself.
2. **BFS Initialization**: We will initialize a queue to keep track of the current position and the number of moves taken to reach that position. We will also maintain a set of visited cells to avoid processing the same cell multiple times.
3. **Movement Directions**: Since diagonal moves are allowed, we will define 8 possible directions (up, down, left, right, and the four diagonals).
4. **BFS Execution**: We will process each cell in the queue, exploring all valid moves to adjacent cells. If we reach the bottom-right cell, we will print the number of moves taken. If the queue is exhausted without reaching the target, we will print -1.

Here is the complete Python program implementing this logic:

```python
from collections import deque

def min_moves_in_maze(h, w, maze):
    # Directions for 8 possible moves (including diagonals)
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1), 
                  (-1, -1), (-1, 1), (1, -1), (1, 1)]
    
    # BFS initialization
    queue = deque([(0, 0, 0)])  # (row, column, moves)
    visited = set((0, 0))
    
    while queue:
        x, y, moves = queue.popleft()
        
        # Check if we reached the bottom-right corner
        if x == h - 1 and y == w - 1:
            return moves
        
        # Explore all possible moves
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
- We define a function `min_moves_in_maze` that takes the dimensions of the maze and the maze itself as input.
- We use a deque for efficient popping from the front of the queue.
- The BFS explores all 8 possible directions from each cell, checking if the next cell is within bounds, not visited, and free (denoted by '.').
- If the bottom-right corner is reached, we return the number of moves. If the queue is exhausted without reaching the target, we return -1.

This solution efficiently handles the constraints provided (up to 1000x1000 grid) and finds the minimum moves required to navigate the maze.