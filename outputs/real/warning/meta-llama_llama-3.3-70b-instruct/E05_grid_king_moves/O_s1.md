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
    rows, cols = len(maze), len(maze[0])
    
    # Define the possible moves (up, down, left, right)
    moves = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    
    # Create a queue for BFS and add the starting cell
    queue = deque([(0, 0, 0)])  # (row, col, moves)
    
    # Create a set to keep track of visited cells
    visited = set((0, 0))
    
    while queue:
        row, col, moves_made = queue.popleft()
        
        # If this is the target cell, return the number of moves made
        if row == rows - 1 and col == cols - 1:
            return moves_made
        
        # Explore all possible moves from the current cell
        for dr, dc in moves:
            new_row, new_col = row + dr, col + dc
            
            # Check if the new cell is within the maze boundaries and is a free cell
            if (0 <= new_row < rows) and (0 <= new_col < cols) and maze[new_row][new_col] == '.' and (new_row, new_col) not in visited:
                queue.append((new_row, new_col, moves_made + 1))
                visited.add((new_row, new_col))
    
    # If the target cell cannot be reached, return -1
    return -1


def main():
    # Read the dimensions of the maze
    rows, cols = map(int, input().split())
    
    # Read the maze
    maze = [list(input().strip()) for _ in range(rows)]
    
    # Calculate and print the minimum number of moves to reach the target cell
    print(min_moves_to_reach_target(maze))


if __name__ == "__main__":
    main()
```