To solve the problem of finding the minimum number of moves in a maze represented by a grid, we can use the Breadth-First Search (BFS) algorithm. BFS is particularly suitable for this problem because it explores all possible moves level by level, ensuring that we find the shortest path in an unweighted grid.

Here's a complete Python program that implements this approach:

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
        
        # Explore all possible directions
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            # Check if the new position is within bounds and is free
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

### Explanation of the Code:

1. **Input Handling**: The program reads the entire input at once and splits it into lines. The first line contains the dimensions of the maze, and the subsequent lines represent the maze itself.

2. **BFS Function**: The `bfs` function implements the BFS algorithm:
   - It initializes a queue with the starting position `(0, 0)` and a distance of `0`.
   - It uses a set to keep track of visited cells to avoid cycles.
   - It explores all four possible directions (up, down, left, right) from the current cell.
   - If it reaches the bottom-right corner, it returns the distance.
   - If the queue is exhausted without reaching the target, it returns `-1`.

3. **Main Function**: The `main` function orchestrates reading the input, calling the BFS function, and printing the result.

### Complexity:
- **Time Complexity**: O(h * w) in the worst case, where every cell is visited once.
- **Space Complexity**: O(h * w) for the visited set and the queue.

This implementation efficiently finds the minimum number of moves in the maze or determines if the target is unreachable.