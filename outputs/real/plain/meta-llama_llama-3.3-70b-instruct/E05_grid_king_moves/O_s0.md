```python
from collections import deque

def min_moves_to_target(maze):
    """
    This function calculates the minimum number of moves to reach the target cell in a maze.
    
    Args:
    maze (list): A 2D list representing the maze. '.' represents a free cell and '#' represents a wall.
    
    Returns:
    int: The minimum number of moves to reach the target cell. Returns -1 if the target cell cannot be reached.
    """
    
    # Get the dimensions of the maze
    h = len(maze)
    w = len(maze[0])
    
    # Define the possible moves (up, down, left, right)
    moves = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    
    # Create a queue for BFS and add the starting cell
    queue = deque([(0, 0, 0)])  # (x, y, distance)
    
    # Create a set to store the visited cells
    visited = set((0, 0))
    
    while queue:
        x, y, dist = queue.popleft()
        
        # If this is the target cell, return the distance
        if x == h - 1 and y == w - 1:
            return dist
        
        # Explore the neighbors
        for dx, dy in moves:
            nx, ny = x + dx, y + dy
            
            # Check if the neighbor is within the maze and is a free cell and not visited
            if (0 <= nx < h) and (0 <= ny < w) and maze[nx][ny] == '.' and (nx, ny) not in visited:
                queue.append((nx, ny, dist + 1))
                visited.add((nx, ny))
    
    # If the target cell cannot be reached, return -1
    return -1


def main():
    # Read the dimensions of the maze
    h, w = map(int, input().split())
    
    # Read the maze
    maze = [list(input().strip()) for _ in range(h)]
    
    # Calculate and print the minimum number of moves to reach the target cell
    print(min_moves_to_target(maze))


if __name__ == "__main__":
    main()
```