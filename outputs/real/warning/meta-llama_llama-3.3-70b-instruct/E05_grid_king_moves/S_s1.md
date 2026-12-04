```python
from collections import deque

def min_moves_to_deliver_package(h, w, grid):
    """
    Calculate the minimum number of moves for the robot to deliver the package.

    Args:
    h (int): The number of rows in the grid.
    w (int): The number of columns in the grid.
    grid (list): A 2D list representing the office floor, where '.' represents a free cell and '#' represents a wall.

    Returns:
    int: The minimum number of moves required to deliver the package, or -1 if it's impossible.
    """

    # Define the possible moves (up, down, left, right)
    moves = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    # Create a queue for BFS, containing the starting cell
    queue = deque([(0, 0, 0)])  # (row, column, moves)

    # Create a set to store visited cells
    visited = set((0, 0))

    while queue:
        row, col, moves_made = queue.popleft()

        # If this is the destination cell, return the number of moves
        if row == h - 1 and col == w - 1:
            return moves_made

        # Explore all possible moves from the current cell
        for dr, dc in moves:
            new_row, new_col = row + dr, col + dc

            # Check if the new cell is within the grid boundaries and is not a wall
            if (0 <= new_row < h) and (0 <= new_col < w) and grid[new_row][new_col] == '.' and (new_row, new_col) not in visited:
                queue.append((new_row, new_col, moves_made + 1))
                visited.add((new_row, new_col))

    # If the loop finishes without finding the destination, it's impossible to deliver the package
    return -1


def main():
    # Read the grid dimensions
    h, w = map(int, input().split())

    # Read the grid
    grid = [input() for _ in range(h)]

    # Calculate and print the minimum number of moves
    print(min_moves_to_deliver_package(h, w, grid))


if __name__ == "__main__":
    main()
```