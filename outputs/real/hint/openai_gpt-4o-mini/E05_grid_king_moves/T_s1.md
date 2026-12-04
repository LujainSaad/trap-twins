Here's a complete Python program that solves the Maze Runner problem as described. The program uses a breadth-first search (BFS) algorithm to find the minimum number of moves from the top-left cell to the bottom-right cell of the maze, allowing for diagonal moves.

```python
from collections import deque
import sys

def bfs(maze, h, w):
    # Directions for moving in 8 possible ways (4 cardinal + 4 diagonal)
    directions = [
        (-1, 0), (1, 0), (0, -1), (0, 1),  # Up, Down, Left, Right
        (-1, -1), (-1, 1), (1, -1), (1, 1)  # Diagonal moves
    ]
    
    # Queue for BFS
    queue = deque([(0, 0, 0)])  # (row, column, distance)
    visited = set((0, 0))  # Set to track visited cells

    while queue:
        x, y, dist = queue.popleft()
        
        # If we reached the bottom-right corner
        if x == h - 1 and y == w - 1:
            return dist
        
        # Explore all possible directions
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            # Check if the new position is within bounds and not a wall
            if 0 <= nx < h and 0 <= ny < w and (nx, ny) not in visited and maze[nx][ny] == '.':
                visited.add((nx, ny))
                queue.append((nx, ny, dist + 1))
    
    # If we exhaust the queue without finding the bottom-right corner
    return -1

def main():
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read dimensions
    h, w = map(int, data[0].split())
    
    # Read the maze
    maze = [data[i + 1] for i in range(h)]
    
    # Get the result from BFS
    result = bfs(maze, h, w)
    
    # Print the result
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation:
1. **Input Handling**: The program reads the entire input at once and splits it into lines. The first line contains the dimensions of the maze, and the subsequent lines represent the maze itself.

2. **BFS Implementation**: The BFS function explores the maze using a queue. It checks all 8 possible moves (up, down, left, right, and the 4 diagonal moves). If it reaches the bottom-right corner, it returns the distance (number of moves). If it exhausts all possibilities without reaching the target, it returns -1.

3. **Output**: The result is printed, which is either the minimum number of moves or -1 if the target is unreachable.

### Usage:
To run the program, you would typically provide input through standard input (stdin), which is common in competitive programming and coding challenges.