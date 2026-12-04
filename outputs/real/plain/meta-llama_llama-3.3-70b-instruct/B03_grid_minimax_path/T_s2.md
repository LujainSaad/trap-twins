```python
import sys
from collections import deque

def min_cost_walk(h, w, grid):
    """
    Find the minimum cost to walk from the top-left cell to the bottom-right cell.
    
    Args:
    h (int): The number of rows in the grid.
    w (int): The number of columns in the grid.
    grid (list): A 2D list representing the grid, where each cell contains a height.
    
    Returns:
    int: The minimum cost to walk from the top-left cell to the bottom-right cell.
    """
    
    # Define the possible directions to move
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    
    # Initialize the minimum cost to infinity
    min_cost = float('inf')
    
    # Define a helper function to perform BFS
    def bfs(mid):
        """
        Perform BFS to check if it's possible to walk with a cost less than or equal to mid.
        
        Args:
        mid (int): The maximum cost to walk.
        
        Returns:
        bool: True if it's possible to walk with a cost less than or equal to mid, False otherwise.
        """
        
        # Initialize a queue with the top-left cell
        queue = deque([(0, 0)])
        
        # Initialize a set to keep track of visited cells
        visited = set((0, 0))
        
        # Perform BFS
        while queue:
            x, y = queue.popleft()
            
            # If we've reached the bottom-right cell, return True
            if x == h - 1 and y == w - 1:
                return True
            
            # Explore all possible directions
            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                
                # Check if the new cell is within the grid and has a height less than or equal to mid
                if (0 <= nx < h and 0 <= ny < w and grid[nx][ny] <= mid and (nx, ny) not in visited):
                    queue.append((nx, ny))
                    visited.add((nx, ny))
        
        # If we've reached this point, it's not possible to walk with a cost less than or equal to mid
        return False
    
    # Perform binary search to find the minimum cost
    left, right = 0, max(max(row) for row in grid)
    while left < right:
        mid = (left + right) // 2
        if bfs(mid):
            right = mid
        else:
            left = mid + 1
    
    # The minimum cost is the left value
    return left

# Read the input
h, w = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(h)]

# Find and print the minimum cost
min_cost = min_cost_walk(h, w, grid)
print(min_cost)
```