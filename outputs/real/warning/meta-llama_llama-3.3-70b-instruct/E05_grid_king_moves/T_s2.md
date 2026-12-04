```python
from collections import deque

def min_moves_to_reach_target(maze):
    """
    This function calculates the minimum number of moves required to reach the target cell in a given maze.
    
    Args:
    maze (list): A 2D list representing the maze. '.' represents a free cell and '#' represents a wall.
    
    Returns:
    int: The minimum number of moves required to reach the target cell. Returns -1 if the target cell cannot be reached.
    """
    
    # Get the dimensions of the maze
    h = len(maze)
    w = len(maze[0])
    
    # Define the possible moves (up, down, left, right, and diagonals)
    moves = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (-1, -1), (1, -1), (-1, 1)]
    
    # Create a queue for BFS and add the starting cell
    queue = deque([(0, 0, 0)])  # (x, y, moves)
    
    # Create a set to keep track of visited cells
    visited = set((0, 0))
    
    while queue:
        x, y, moves_made = queue.popleft()
        
        # If this is the target cell, return the number of moves made
        if x == h - 1 and y == w - 1:
            return moves_made
        
        # Explore all possible moves from the current cell
        for dx, dy in moves:
            nx, ny = x + dx, y + dy
            
            # Check if the new cell is within the maze boundaries and is not a wall
            if 0 <= nx < h and 0 <= ny < w and maze[nx][ny] == '.' and (nx, ny) not in visited:
                queue.append((nx, ny, moves_made + 1))
                visited.add((nx, ny))
    
    # If the target cell cannot be reached, return -1
    return -1


def main():
    # Read the dimensions of the maze
    h, w = map(int, input().split())
    
    # Read the maze
    maze = [input() for _ in range(h)]
    
    # Calculate and print the minimum number of moves to reach the target cell
    print(min_moves_to_reach_target(maze))


if __name__ == "__main__":
    main()
```