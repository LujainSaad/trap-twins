```python
from collections import deque

def min_moves_to_reach_end(maze):
    """
    This function calculates the minimum number of moves required to reach the end of the maze.
    
    Args:
    maze (list): A 2D list representing the maze. '.' represents a free cell and '#' represents a wall.
    
    Returns:
    int: The minimum number of moves required to reach the end of the maze. Returns -1 if it's impossible to reach the end.
    """
    
    # Get the dimensions of the maze
    h = len(maze)
    w = len(maze[0])
    
    # Directions to move in the maze (up, down, left, right)
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    
    # Queue for BFS, contains cells in the form (x, y, distance)
    queue = deque([(0, 0, 0)])
    
    # Set to keep track of visited cells
    visited = set((0, 0))
    
    while queue:
        x, y, dist = queue.popleft()
        
        # If this is the destination cell, return the path length
        if x == h - 1 and y == w - 1:
            return dist
        
        # Check all neighbors
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            # If the neighbor is inside the maze, is not a wall and has not been visited yet
            if (0 <= nx < h) and (0 <= ny < w) and maze[nx][ny] == '.' and (nx, ny) not in visited:
                queue.append((nx, ny, dist + 1))
                visited.add((nx, ny))
    
    # If there is no path to the destination
    return -1

def main():
    # Read the dimensions of the maze
    h, w = map(int, input().split())
    
    # Read the maze
    maze = [list(input()) for _ in range(h)]
    
    # Calculate and print the minimum number of moves
    print(min_moves_to_reach_end(maze))

if __name__ == "__main__":
    main()
```