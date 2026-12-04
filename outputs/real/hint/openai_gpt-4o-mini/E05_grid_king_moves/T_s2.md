Here's a complete Python program that solves the Maze Runner problem as described. The program uses a breadth-first search (BFS) algorithm to find the minimum number of moves from the top-left corner to the bottom-right corner of the maze, allowing for diagonal moves.

```python
from collections import deque

def min_moves_to_exit(h, w, maze):
    # Directions for 8 possible moves (including diagonals)
    directions = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),          (0, 1),
        (1, -1), (1, 0), (1, 1)
    ]
    
    # BFS initialization
    queue = deque([(0, 0)])  # Start from the top-left corner
    distances = [[-1] * w for _ in range(h)]
    distances[0][0] = 0  # Starting point distance is 0
    
    while queue:
        x, y = queue.popleft()
        
        # Check all possible moves
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            # Check if the new position is within bounds and is free
            if 0 <= nx < h and 0 <= ny < w and maze[nx][ny] == '.' and distances[nx][ny] == -1:
                distances[nx][ny] = distances[x][y] + 1
                queue.append((nx, ny))
                
                # Early exit if we reach the bottom-right corner
                if nx == h - 1 and ny == w - 1:
                    return distances[nx][ny]
    
    # If we finish the BFS and haven't reached the bottom-right corner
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
2. **BFS Algorithm**: 
   - It initializes a queue for BFS and a distance matrix to keep track of the number of moves taken to reach each cell.
   - It explores all 8 possible directions (including diagonals) from the current cell.
   - If a valid move is found (i.e., within bounds and not a wall), it updates the distance and adds the new position to the queue.
   - If the bottom-right corner is reached, it immediately returns the number of moves.
3. **Output**: Finally, it prints the minimum number of moves or `-1` if the bottom-right corner cannot be reached.

### Complexity:
- The time complexity is O(h * w) since each cell is processed at most once.
- The space complexity is also O(h * w) due to the distance matrix and the queue used for BFS.