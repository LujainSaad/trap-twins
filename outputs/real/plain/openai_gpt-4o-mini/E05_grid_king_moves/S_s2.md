Here's a complete Python program that solves the problem of finding the minimum number of moves a robot needs to make to deliver a package from the top-left cell to the bottom-right cell in a grid with walls. The program uses a breadth-first search (BFS) algorithm to explore the grid.

```python
from collections import deque
import sys

def min_moves_to_deliver(h, w, grid):
    # Directions for moving up, down, left, right
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    # BFS initialization
    queue = deque([(0, 0, 0)])  # (row, column, moves)
    visited = set((0, 0))
    
    while queue:
        x, y, moves = queue.popleft()
        
        # If we reach the bottom-right corner
        if x == h - 1 and y == w - 1:
            return moves
        
        # Explore all possible directions
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            # Check if the new position is within bounds and not a wall
            if 0 <= nx < h and 0 <= ny < w and (nx, ny) not in visited and grid[nx][ny] == '.':
                visited.add((nx, ny))
                queue.append((nx, ny, moves + 1))
    
    # If we exhaust the queue without finding the bottom-right corner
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
   - It initializes a queue with the starting position (0, 0) and a move count of 0.
   - It uses a set to keep track of visited cells to avoid processing the same cell multiple times.
   - For each cell, it checks all four possible directions (up, down, left, right) and adds valid moves to the queue.
3. **Termination**: If the bottom-right corner is reached, it returns the number of moves. If the queue is exhausted without reaching the target, it returns -1.
4. **Output**: Finally, it prints the result.

This program efficiently finds the minimum number of moves using BFS, which is suitable for unweighted grids like this one.