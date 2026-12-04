Here's a complete Python program that solves the problem of finding the minimum number of moves a robot needs to make to deliver a package from the top-left corner to the bottom-right corner of a grid, while navigating around walls. The program uses a breadth-first search (BFS) algorithm to explore the grid.

```python
from collections import deque
import sys

def min_moves_to_deliver(h, w, grid):
    # Directions for moving in the grid (right, down, left, up)
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    
    # BFS setup
    queue = deque([(0, 0)])  # Start from the top-left corner
    visited = [[False] * w for _ in range(h)]
    visited[0][0] = True
    moves = 0
    
    while queue:
        # Number of nodes at the current level
        for _ in range(len(queue)):
            x, y = queue.popleft()
            
            # If we reached the bottom-right corner
            if x == h - 1 and y == w - 1:
                return moves
            
            # Explore all possible directions
            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                
                # Check if the new position is within bounds and not a wall
                if 0 <= nx < h and 0 <= ny < w and not visited[nx][ny] and grid[nx][ny] == '.':
                    visited[nx][ny] = True
                    queue.append((nx, ny))
        
        # Increment the number of moves after exploring all nodes at the current level
        moves += 1
    
    # If we exit the loop without having reached the bottom-right corner
    return -1

def main():
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read dimensions
    h, w = map(int, data[0].split())
    
    # Read the grid
    grid = [data[i + 1] for i in range(h)]
    
    # Get the minimum moves
    result = min_moves_to_deliver(h, w, grid)
    
    # Print the result
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation:
1. **Input Handling**: The program reads the input dimensions and the grid configuration.
2. **BFS Algorithm**: It uses a queue to explore the grid level by level:
   - Starting from the top-left corner, it checks all four possible directions (up, down, left, right).
   - If a move is valid (within bounds, not visited, and not a wall), it adds the new position to the queue.
   - If it reaches the bottom-right corner, it returns the number of moves taken.
3. **Output**: If the bottom-right corner is unreachable, it returns -1.

### Usage:
To run the program, provide the input in the specified format. The program will output the minimum number of moves required for the robot to reach its destination or -1 if it's not possible.