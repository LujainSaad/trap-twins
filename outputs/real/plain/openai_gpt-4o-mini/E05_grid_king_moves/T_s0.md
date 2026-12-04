Here's a complete Python program that solves the Maze Runner problem as described. It uses a breadth-first search (BFS) algorithm to find the minimum number of moves from the top-left corner to the bottom-right corner of the maze.

```python
from collections import deque

def min_moves_to_exit(h, w, maze):
    # Directions for moving to adjacent cells (including diagonals)
    directions = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),          (0, 1),
        (1, -1), (1, 0), (1, 1)
    ]
    
    # BFS initialization
    queue = deque([(0, 0, 0)])  # (row, column, moves)
    visited = set((0, 0))
    
    while queue:
        x, y, moves = queue.popleft()
        
        # Check if we reached the bottom-right corner
        if x == h - 1 and y == w - 1:
            return moves
        
        # Explore all possible moves
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            # Check if the new position is within bounds and not a wall
            if 0 <= nx < h and 0 <= ny < w and (nx, ny) not in visited and maze[nx][ny] == '.':
                visited.add((nx, ny))
                queue.append((nx, ny, moves + 1))
    
    # If we exhaust the queue without finding the exit
    return -1

def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    h, w = map(int, data[0].split())
    maze = data[1:h + 1]
    
    result = min_moves_to_exit(h, w, maze)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation:
1. **Input Handling**: The program reads the dimensions of the maze and the maze itself from standard input.
2. **BFS Implementation**: The BFS algorithm is implemented using a queue (from `collections.deque`). It explores all possible moves from the current position, including diagonal moves.
3. **Visited Tracking**: A set is used to keep track of visited cells to avoid processing the same cell multiple times.
4. **Termination Conditions**: The BFS continues until it either finds the bottom-right corner or exhausts all possible moves, in which case it returns -1.
5. **Output**: Finally, the result is printed, which is either the minimum number of moves or -1 if the exit is unreachable.

This program efficiently handles the constraints provided (up to 1000x1000 grid) and correctly implements the logic required to solve the maze problem.