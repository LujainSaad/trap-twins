```python
from collections import deque

def min_moves(h, w, maze):
    """
    Find the minimum number of moves to reach the bottom-right cell in a maze.

    Args:
    h (int): The height of the maze.
    w (int): The width of the maze.
    maze (list): A 2D list representing the maze, where '.' is a free cell and '#' is a wall.

    Returns:
    int: The minimum number of moves to reach the bottom-right cell, or -1 if it's impossible.
    """
    # Define the possible moves (up, down, left, right, and diagonals)
    moves = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (-1, -1), (1, -1), (-1, 1)]

    # Create a queue for BFS, starting with the top-left cell
    queue = deque([(0, 0, 0)])  # (x, y, moves)

    # Create a set to keep track of visited cells
    visited = set((0, 0))

    while queue:
        x, y, num_moves = queue.popleft()

        # If we've reached the bottom-right cell, return the number of moves
        if x == h - 1 and y == w - 1:
            return num_moves

        # Explore all possible moves from the current cell
        for dx, dy in moves:
            nx, ny = x + dx, y + dy

            # Check if the new cell is within the maze boundaries and is a free cell
            if (0 <= nx < h) and (0 <= ny < w) and maze[nx][ny] == '.' and (nx, ny) not in visited:
                queue.append((nx, ny, num_moves + 1))
                visited.add((nx, ny))

    # If we've explored all reachable cells and haven't found the bottom-right cell, return -1
    return -1


def main():
    # Read the maze dimensions
    h, w = map(int, input().split())

    # Read the maze
    maze = [list(input().strip()) for _ in range(h)]

    # Find and print the minimum number of moves
    print(min_moves(h, w, maze))


if __name__ == "__main__":
    main()
```