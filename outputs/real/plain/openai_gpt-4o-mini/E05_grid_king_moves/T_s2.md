Here's a complete Python program that solves the Maze Runner problem as described. The program uses a breadth-first search (BFS) algorithm to find the minimum number of moves from the top-left cell to the bottom-right cell in the maze.

```python
from collections import deque

def min_moves_to_exit(h, w, maze):
    # Directions for moving: 8 possible directions (including diagonals)
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1), 
                  (-1, -1), (-1, 1), (1, -1), (1, 1)]
    
    # BFS setup
    queue = deque([(0, 0, 0)])  # (row, column, moves)
    visited = [[False] * w for _ in range(h)]
    visited[0][0] = True
    
    while queue:
        x, y, moves = queue.popleft()
        
        # If we reached the bottom-right corner
        if x == h - 1 and y == w - 1:
            return moves
        
        # Explore all 8 possible directions
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            # Check if the new position is within bounds and not a wall
            if 0 <= nx < h and 0 <= ny < w and not visited[nx][ny] and maze[nx][ny] == '.':
                visited[nx][ny] = True
                queue.append((nx, ny, moves + 1))
    
    # If we exhaust the queue without finding the bottom-right corner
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
1. **Input Reading**: The program reads the dimensions of the maze and the maze itself from standard input.
2. **BFS Implementation**: It uses a queue to explore the maze. The BFS starts from the top-left corner (0, 0) and explores all 8 possible directions (including diagonal moves).
3. **Visited Tracking**: A 2D list `visited` keeps track of which cells have been visited to avoid cycles.
4. **Move Counting**: Each time a valid move is made, the move count is incremented.
5. **Output**: If the bottom-right corner is reached, the number of moves is printed. If it cannot be reached, `-1` is printed.

### Complexity:
- **Time Complexity**: O(h * w) in the worst case, as each cell can be processed once.
- **Space Complexity**: O(h * w) for the visited array and the queue. 

This program efficiently finds the minimum number of moves required to traverse the maze or determines if the destination is unreachable.