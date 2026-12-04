To solve the problem of finding the shortest path for a robot navigating through a grid with walls, we can utilize the Breadth-First Search (BFS) algorithm. BFS is particularly suitable for this problem because it explores all possible paths level by level, ensuring that the first time it reaches the target cell, it does so using the minimum number of moves.

Here's a complete Python program that implements this approach:

```python
from collections import deque
import sys

def bfs_min_moves(grid, h, w):
    # Directions for moving up, down, left, right
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    # Queue for BFS
    queue = deque([(0, 0, 0)])  # (row, column, moves)
    visited = set((0, 0))  # Set to track visited cells
    
    while queue:
        x, y, moves = queue.popleft()
        
        # If we reach the bottom-right corner
        if x == h - 1 and y == w - 1:
            return moves
        
        # Explore all possible directions
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            # Check if the new position is within bounds and not a wall
            if 0 <= nx < h and 0 <= ny < w and grid[nx][ny] == '.' and (nx, ny) not in visited:
                visited.add((nx, ny))
                queue.append((nx, ny, moves + 1))
    
    # If we exhaust the queue without finding the target
    return -1

def main():
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read dimensions
    h, w = map(int, data[0].split())
    
    # Read the grid
    grid = [data[i + 1] for i in range(h)]
    
    # Get the minimum moves using BFS
    result = bfs_min_moves(grid, h, w)
    
    # Print the result
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Handling**: The program reads the entire input at once, splits it into lines, and extracts the dimensions of the grid and the grid itself.

2. **BFS Implementation**:
   - We initialize a queue with the starting position `(0, 0)` and the initial move count `0`.
   - A set `visited` is used to keep track of the cells that have already been explored to prevent cycles.
   - We define possible movements (up, down, left, right) using a list of tuples.
   - In each iteration, we dequeue a position and check if it is the target cell `(h-1, w-1)`. If it is, we return the number of moves taken to reach there.
   - For each possible move, we calculate the new position and check if it is valid (within bounds, not a wall, and not visited). If valid, we mark it as visited and enqueue it with an incremented move count.

3. **Output**: Finally, the program prints the minimum number of moves required to reach the target cell or `-1` if it is unreachable.

### Complexity:
- **Time Complexity**: O(h * w) in the worst case, as each cell can be visited once.
- **Space Complexity**: O(h * w) for the queue and visited set. 

This solution efficiently handles the constraints provided (grid size up to 1000x1000).