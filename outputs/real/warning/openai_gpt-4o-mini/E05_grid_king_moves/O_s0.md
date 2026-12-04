To solve the problem of finding the minimum number of moves in a maze represented by a grid, we can use the Breadth-First Search (BFS) algorithm. BFS is particularly suitable for this problem because it explores all possible moves level by level, ensuring that we find the shortest path in an unweighted grid.

Here's a step-by-step breakdown of the approach:

1. **Input Reading**: We'll read the dimensions of the maze and the maze itself.
2. **BFS Initialization**: We'll initialize a queue to keep track of our current position and the number of moves taken to reach there. We'll also maintain a set to track visited cells to avoid processing the same cell multiple times.
3. **Exploration**: From each cell, we can move to its adjacent cells (up, down, left, right) if they are free (denoted by '.') and haven't been visited yet.
4. **Termination**: If we reach the bottom-right cell, we print the number of moves taken. If the queue is exhausted and we haven't reached the target cell, we print -1.

Here's the complete Python program implementing this logic:

```python
from collections import deque
import sys

def bfs(maze, h, w):
    # Directions for moving in the maze (right, down, left, up)
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    
    # Queue for BFS: stores (row, column, moves)
    queue = deque([(0, 0, 0)])  # Start from the top-left corner (0, 0) with 0 moves
    visited = set((0, 0))  # Set to track visited cells
    
    while queue:
        x, y, moves = queue.popleft()
        
        # If we reach the bottom-right corner
        if x == h - 1 and y == w - 1:
            return moves
        
        # Explore all possible directions
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            # Check if the new position is within bounds and is free
            if 0 <= nx < h and 0 <= ny < w and maze[nx][ny] == '.' and (nx, ny) not in visited:
                visited.add((nx, ny))
                queue.append((nx, ny, moves + 1))
    
    # If we exhaust the queue without reaching the bottom-right corner
    return -1

def main():
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read dimensions
    h, w = map(int, data[0].split())
    
    # Read the maze
    maze = [data[i + 1] for i in range(h)]
    
    # Perform BFS to find the minimum moves
    result = bfs(maze, h, w)
    
    # Print the result
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We use `deque` from the `collections` module for efficient popping from the front of the queue.
- The `bfs` function implements the BFS algorithm to explore the maze.
- The `main` function handles input reading and initiates the BFS process.
- The program prints the minimum number of moves required to reach the bottom-right corner or -1 if it's unreachable.

### Complexity:
- **Time Complexity**: O(h * w), since in the worst case, we may visit every cell once.
- **Space Complexity**: O(h * w) for the visited set and the queue. 

This solution is efficient given the constraints (1 ≤ h, w ≤ 1000).