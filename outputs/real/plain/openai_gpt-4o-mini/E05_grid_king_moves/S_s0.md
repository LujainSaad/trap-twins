Here's a complete Python program that solves the problem of finding the minimum number of moves a robot needs to make to deliver a package from the top-left cell to the bottom-right cell on a grid, while avoiding walls. The program uses the Breadth-First Search (BFS) algorithm to explore the grid.

```python
from collections import deque
import sys

def min_moves_to_deliver(h, w, grid):
    # Directions for moving up, down, left, right
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    # BFS queue
    queue = deque([(0, 0, 0)])  # (row, column, moves)
    visited = set((0, 0))  # Set to keep track of visited cells
    
    while queue:
        x, y, moves = queue.popleft()
        
        # If we reached the bottom-right corner
        if x == h - 1 and y == w - 1:
            return moves
        
        # Explore all possible directions
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            # Check if the new position is within bounds and not a wall
            if 0 <= nx < h and 0 <= ny < w and (nx, ny) not in visited and grid[nx][ny] == '.':
                visited.add((nx, ny))
                queue.append((nx, ny, moves + 1))
    
    # If we exhaust the queue without reaching the bottom-right corner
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
1. **Input Handling**: The program reads the dimensions of the grid and the grid itself from standard input.
2. **BFS Implementation**: 
   - A queue is initialized with the starting position (0, 0) and the number of moves (0).
   - A set is used to keep track of visited cells to avoid processing the same cell multiple times.
   - The BFS explores all four possible directions (up, down, left, right) from the current cell.
   - If the bottom-right corner is reached, the number of moves is returned.
3. **Output**: If the bottom-right corner cannot be reached, the program returns -1.

### Usage:
To run the program, provide the input in the specified format, and it will output the minimum number of moves required.