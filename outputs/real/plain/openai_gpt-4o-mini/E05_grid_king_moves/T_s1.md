Here's a complete Python program that solves the Maze Runner problem using a breadth-first search (BFS) approach. The program reads the maze configuration from standard input and calculates the minimum number of moves required to reach the bottom-right cell from the top-left cell.

```python
from collections import deque
import sys

def bfs(maze, h, w):
    # Directions for moving in 8 possible ways (including diagonals)
    directions = [(-1, -1), (-1, 0), (-1, 1), 
                  (0, -1),          (0, 1), 
                  (1, -1), (1, 0), (1, 1)]
    
    # Queue for BFS
    queue = deque([(0, 0)])  # Start from the top-left corner
    # Distance array to keep track of moves
    distance = [[-1] * w for _ in range(h)]
    distance[0][0] = 0  # Starting point
    
    while queue:
        x, y = queue.popleft()
        
        # Check all possible directions
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            # Check if the new position is within bounds and is free
            if 0 <= nx < h and 0 <= ny < w and maze[nx][ny] == '.' and distance[nx][ny] == -1:
                distance[nx][ny] = distance[x][y] + 1
                queue.append((nx, ny))
                
                # If we reach the bottom-right corner, return the distance
                if nx == h - 1 and ny == w - 1:
                    return distance[nx][ny]
    
    # If we finish BFS and haven't reached the bottom-right corner
    return -1

def main():
    input = sys.stdin.read
    data = input().splitlines()
    
    h, w = map(int, data[0].split())
    maze = [data[i + 1] for i in range(h)]
    
    result = bfs(maze, h, w)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation:
1. **Input Handling**: The program reads the entire input at once and splits it into lines. The first line contains the dimensions of the maze, and the subsequent lines represent the maze itself.

2. **BFS Implementation**: The BFS function initializes a queue starting from the top-left corner of the maze. It explores all 8 possible directions (including diagonal moves) from the current cell.

3. **Distance Tracking**: A distance matrix keeps track of the number of moves taken to reach each cell. If a cell is visited for the first time, it updates the distance and adds the cell to the queue.

4. **Termination**: If the bottom-right corner is reached during the BFS, the function returns the distance. If the BFS completes without reaching the target, it returns -1.

5. **Output**: The result is printed as specified.

This program efficiently finds the minimum number of moves in a maze with the given constraints.