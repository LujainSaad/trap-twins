Here's a complete Python program that solves the Maze Runner problem using Breadth-First Search (BFS) to find the minimum number of moves from the top-left cell to the bottom-right cell in a grid. The program reads the maze configuration from standard input and outputs the minimum number of moves required.

```python
from collections import deque
import sys

def bfs(maze, h, w):
    # Directions for moving up, down, left, right
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    queue = deque([(0, 0, 0)])  # (row, column, distance)
    visited = set((0, 0))  # Set to keep track of visited cells

    while queue:
        x, y, dist = queue.popleft()

        # If we reach the bottom-right corner
        if x == h - 1 and y == w - 1:
            return dist

        # Explore neighbors
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            # Check if the new position is within bounds and not a wall
            if 0 <= nx < h and 0 <= ny < w and maze[nx][ny] == '.' and (nx, ny) not in visited:
                visited.add((nx, ny))
                queue.append((nx, ny, dist + 1))

    # If we exhaust the queue without reaching the bottom-right corner
    return -1

def main():
    input = sys.stdin.read
    data = input().splitlines()
    
    h, w = map(int, data[0].split())
    maze = data[1:h + 1]
    
    result = bfs(maze, h, w)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation:
1. **Input Handling**: The program reads the entire input at once and splits it into lines. The first line contains the dimensions of the maze, and the subsequent lines represent the maze itself.

2. **BFS Function**: The `bfs` function implements the breadth-first search algorithm:
   - It initializes a queue with the starting position (top-left corner) and a distance of 0.
   - It uses a set to track visited cells to avoid processing the same cell multiple times.
   - For each cell, it checks its four possible neighbors (up, down, left, right) and adds them to the queue if they are within bounds, free (denoted by `.`), and not visited.
   - If the bottom-right corner is reached, it returns the distance (number of moves).
   - If the queue is exhausted without reaching the target, it returns -1.

3. **Main Function**: The `main` function orchestrates reading the input, calling the BFS function, and printing the result.

### Usage:
To use this program, you can run it in an environment that allows you to provide standard input, or you can modify the input section to read from a file or predefined strings for testing purposes.