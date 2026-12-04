Here is a complete Python 3 program that solves the Maze Runner problem using Breadth-First Search (BFS) to find the minimum number of moves from the top-left cell to the bottom-right cell in a grid maze:

```python
from collections import deque
import sys

def bfs(maze, h, w):
    # Directions for moving up, down, left, right
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    # Queue for BFS
    queue = deque([(0, 0, 0)])  # (row, column, distance)
    visited = set((0, 0))  # Set to keep track of visited cells
    
    while queue:
        x, y, dist = queue.popleft()
        
        # If we reached the bottom-right corner
        if x == h - 1 and y == w - 1:
            return dist
        
        # Explore neighbors
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            # Check if the new position is within bounds and is free
            if 0 <= nx < h and 0 <= ny < w and (nx, ny) not in visited and maze[nx][ny] == '.':
                visited.add((nx, ny))
                queue.append((nx, ny, dist + 1))
    
    # If we exhaust the queue without reaching the bottom-right corner
    return -1

def main():
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read dimensions
    h, w = map(int, data[0].split())
    
    # Read the maze
    maze = [data[i + 1] for i in range(h)]
    
    # Get the minimum moves using BFS
    result = bfs(maze, h, w)
    
    # Print the result
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation:
1. **Input Reading**: The program reads the dimensions of the maze and the maze itself from standard input.
2. **BFS Implementation**: The BFS function explores all possible moves from the current cell, marking cells as visited to avoid cycles. It uses a queue to keep track of the cells to explore next, along with the distance from the start.
3. **Direction Handling**: The program checks all four possible directions (up, down, left, right) to find free cells.
4. **Output**: If the bottom-right corner is reached, the distance is returned; otherwise, `-1` is returned if it's not reachable.

### Usage:
To run the program, you can provide input through standard input. For example, you can save the input in a text file and use redirection in the command line, or you can run it in an environment that allows you to provide input directly.