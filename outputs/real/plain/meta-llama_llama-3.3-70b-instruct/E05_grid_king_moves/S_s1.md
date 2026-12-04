```python
from collections import deque

def min_moves_to_target(grid):
    """
    This function calculates the minimum number of moves required to reach the target cell from the source cell in a grid.
    
    Args:
    grid (list): A 2D list representing the grid, where '.' represents a free cell and '#' represents a wall.
    
    Returns:
    int: The minimum number of moves required to reach the target cell. If the target cell cannot be reached, returns -1.
    """
    
    # Get the number of rows and columns in the grid
    rows, cols = len(grid), len(grid[0])
    
    # Define the possible moves (up, down, left, right)
    moves = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    
    # Create a queue for BFS and add the source cell
    queue = deque([(0, 0, 0)])  # (row, col, moves)
    
    # Create a set to store the visited cells
    visited = set((0, 0))
    
    while queue:
        row, col, moves_made = queue.popleft()
        
        # If the current cell is the target cell, return the number of moves made
        if row == rows - 1 and col == cols - 1:
            return moves_made
        
        # Explore the neighbors of the current cell
        for dr, dc in moves:
            nr, nc = row + dr, col + dc
            
            # Check if the neighbor is within the grid boundaries and is a free cell
            if (0 <= nr < rows) and (0 <= nc < cols) and grid[nr][nc] == '.' and (nr, nc) not in visited:
                queue.append((nr, nc, moves_made + 1))
                visited.add((nr, nc))
    
    # If the target cell cannot be reached, return -1
    return -1


def main():
    # Read the input
    rows, cols = map(int, input().split())
    grid = [input() for _ in range(rows)]
    
    # Calculate and print the minimum number of moves
    print(min_moves_to_target(grid))


if __name__ == "__main__":
    main()
```