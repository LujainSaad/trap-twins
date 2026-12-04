Here's a complete Python program that solves the Maze Runner problem as described. The program uses a breadth-first search (BFS) algorithm to find the minimum number of moves from the top-left cell to the bottom-right cell of the maze, allowing for diagonal moves.

```python
from collections import deque

def min_moves_to_exit(h, w, maze):
    # Directions for moving: 8 possible directions (including diagonals)
    directions = [
        (-1, 0), (1, 0), (0, -1), (0, 1),  # Up, Down, Left, Right
        (-1, -1), (-1, 1), (1, -1), (1, 1)  # Diagonals
    ]
    
    # BFS initialization
    queue = deque([(0, 0)])  # Start from the top-left corner
    distances = [[-1] * w for _ in range(h)]  # Distance grid
    distances[0][0] = 0  # Starting point distance
    
    while queue:
        x, y = queue.popleft()
        
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            # Check if the new position is within bounds and is free
            if 0 <= nx < h and 0 <= ny < w and maze[nx][ny] == '.' and distances[nx][ny] == -1:
                distances[nx][ny] = distances[x][y] + 1
                queue.append((nx, ny))
                
                # Early exit if we reach the bottom-right corner
                if nx == h - 1 and ny == w - 1:
                    return distances[nx][ny]
    
    # If we finish BFS and haven't reached the bottom-right corner
    return -1

def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read dimensions
    h, w = map(int, data[0].split())
    
    # Read the maze
    maze = [data[i + 1] for i in range(h)]
    
    # Get the minimum moves
    result = min_moves_to_exit(h, w, maze)
    
    # Print the result
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation:
1. **Input Handling**: The program reads the dimensions of the maze and the maze itself from standard input.
2. **BFS Algorithm**: It uses a queue to explore the maze. Starting from the top-left corner, it checks all 8 possible directions (including diagonals) for valid moves.
3. **Distance Tracking**: A distance grid keeps track of the number of moves taken to reach each cell. If a cell is visited for the first time, its distance is updated.
4. **Early Exit**: If the bottom-right corner is reached during the BFS, the function immediately returns the number of moves.
5. **Output**: Finally, the program prints the minimum number of moves or `-1` if the bottom-right corner is unreachable.

This solution efficiently handles the constraints provided (up to 1000x1000 grid) and ensures that all possible moves are considered.