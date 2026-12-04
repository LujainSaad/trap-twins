```python
from collections import deque

def min_moves_to_deliver_package(h, w, grid):
    """
    Calculate the minimum number of moves to deliver a package from the top-left cell to the bottom-right cell in a grid.

    Args:
    h (int): The number of rows in the grid.
    w (int): The number of columns in the grid.
    grid (list): A 2D list representing the grid, where '.' represents a free cell and '#' represents a wall.

    Returns:
    int: The minimum number of moves to deliver the package, or -1 if the bottom-right cell cannot be reached.
    """
    # Define the possible moves (up, down, left, right)
    moves = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    # Create a queue for BFS and add the starting cell
    queue = deque([(0, 0, 0)])  # (row, col, moves)

    # Create a set to keep track of visited cells
    visited = set((0, 0))

    while queue:
        row, col, num_moves = queue.popleft()

        # If we've reached the bottom-right cell, return the number of moves
        if row == h - 1 and col == w - 1:
            return num_moves

        # Explore all possible moves from the current cell
        for dr, dc in moves:
            new_row, new_col = row + dr, col + dc

            # Check if the new cell is within the grid boundaries and is a free cell
            if (0 <= new_row < h and 0 <= new_col < w and grid[new_row][new_col] == '.' and
                    (new_row, new_col) not in visited):
                queue.append((new_row, new_col, num_moves + 1))
                visited.add((new_row, new_col))

    # If we've explored all reachable cells and haven't found the bottom-right cell, return -1
    return -1


def main():
    # Read the input
    h, w = map(int, input().split())
    grid = [input() for _ in range(h)]

    # Calculate and print the minimum number of moves
    min_moves = min_moves_to_deliver_package(h, w, grid)
    print(min_moves)


if __name__ == "__main__":
    main()
```