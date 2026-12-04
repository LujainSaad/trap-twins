To solve the problem of finding the minimum number of moves in a maze represented by a grid, we can utilize the Breadth-First Search (BFS) algorithm. BFS is particularly suitable for this problem because it explores all possible paths level by level, ensuring that we find the shortest path in an unweighted grid.

Here's a step-by-step breakdown of the approach:

1. **Input Reading**: We will read the dimensions of the grid and the grid itself.
2. **BFS Initialization**: We will use a queue to keep track of our current position and the number of moves taken to reach that position.
3. **Movement Directions**: Since diagonal moves are allowed, we will define all 8 possible directions (up, down, left, right, and the four diagonals).
4. **Visited Tracking**: We will maintain a set to keep track of visited cells to avoid processing the same cell multiple times.
5. **BFS Execution**: We will dequeue a cell, check all possible moves, and enqueue valid moves until we either reach the bottom-right cell or exhaust all possibilities.
6. **Output**: If we reach the bottom-right cell, we print the number of moves; otherwise, we print -1.

Here's the complete Python program implementing this logic:

```python
from collections import deque

def bfs_min_moves(maze, h, w):
    # Directions for 8 possible moves (including diagonals)
    directions = [
        (-1, 0), (1, 0), (0, -1), (0, 1),  # Up, Down, Left, Right
        (-1, -1), (-1, 1), (1, -1), (1, 1)  # Diagonals
    ]
    
    # Queue for BFS: (row, column, moves)
    queue = deque([(0, 0, 0)])  # Start from the top-left corner
    visited = set((0, 0))  # Mark the starting cell as visited

    while queue:
        x, y, moves = queue.popleft()
        
        # If we reach the bottom-right corner
        if x == h - 1 and y == w - 1:
            return moves
        
        # Explore all possible directions
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            # Check if the new position is within bounds and not a wall
            if 0 <= nx < h and 0 <= ny < w and (nx, ny) not in visited and maze[nx][ny] == '.':
                visited.add((nx, ny))
                queue.append((nx, ny, moves + 1))
    
    # If we exhaust the queue without finding the bottom-right corner
    return -1

def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read dimensions
    h, w = map(int, data[0].split())
    
    # Read the maze
    maze = [data[i + 1] for i in range(h)]
    
    # Get the result from BFS
    result = bfs_min_moves(maze, h, w)
    
    # Print the result
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- The `bfs_min_moves` function implements the BFS algorithm to find the minimum moves from the top-left to the bottom-right of the maze.
- The `main` function handles input reading and initiates the BFS process.
- The program efficiently handles the constraints and outputs the correct result based on the maze configuration.