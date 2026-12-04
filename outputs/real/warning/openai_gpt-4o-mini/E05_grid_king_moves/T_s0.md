To solve the problem of finding the minimum number of moves to traverse a maze from the top-left corner to the bottom-right corner, we can use a breadth-first search (BFS) approach. This is suitable because BFS explores all possible paths level by level, ensuring that we find the shortest path in an unweighted grid like this one.

Here's a step-by-step breakdown of the solution:

1. **Input Reading**: We will read the dimensions of the maze and the maze itself, which consists of free cells (denoted by '.') and walls (denoted by '#').

2. **BFS Initialization**: We will use a queue to facilitate the BFS. The queue will store the current position in the maze and the number of moves taken to reach that position.

3. **Movement Directions**: Since diagonal moves are allowed, we will define 8 possible directions (up, down, left, right, and the four diagonals).

4. **Visited Tracking**: We will maintain a set to track visited cells to avoid processing the same cell multiple times.

5. **BFS Execution**: We will dequeue a cell, check if it is the bottom-right corner, and if not, enqueue all valid neighboring cells that have not been visited yet.

6. **Output**: If we reach the bottom-right corner, we print the number of moves. If the queue is exhausted without reaching the target, we print -1.

Here is the complete Python program implementing the above logic:

```python
from collections import deque
import sys

def bfs(maze, h, w):
    directions = [
        (-1, 0), (1, 0), (0, -1), (0, 1),  # Up, Down, Left, Right
        (-1, -1), (-1, 1), (1, -1), (1, 1)  # Diagonals
    ]
    
    queue = deque([(0, 0, 0)])  # (row, column, moves)
    visited = set((0, 0))
    
    while queue:
        x, y, moves = queue.popleft()
        
        # Check if we've reached the bottom-right corner
        if x == h - 1 and y == w - 1:
            return moves
        
        # Explore all 8 possible directions
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            # Check if the new position is within bounds and is free
            if 0 <= nx < h and 0 <= ny < w and (nx, ny) not in visited and maze[nx][ny] == '.':
                visited.add((nx, ny))
                queue.append((nx, ny, moves + 1))
    
    return -1  # If we exhaust the queue without finding the target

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

### Explanation of the Code:
- We define the `bfs` function to perform the breadth-first search on the maze.
- The `main` function reads the input, initializes the maze, and calls the `bfs` function to get the result.
- The BFS explores all possible moves and tracks the number of moves taken to reach each cell, ensuring we find the shortest path to the destination. If the destination is unreachable, it returns -1.