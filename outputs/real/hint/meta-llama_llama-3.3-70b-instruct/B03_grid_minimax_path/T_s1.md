```python
import sys
from collections import deque

def min_cost_walk(h, w, g):
    """
    Find the minimum cost of a walk from the top-left cell to the bottom-right cell.
    
    The cost of a walk is the largest height among all cells on it, including the first and the last cell.
    
    :param h: The number of rows in the grid.
    :param w: The number of columns in the grid.
    :param g: A 2D list representing the grid, where g[r][c] is the height of the cell at row r and column c.
    :return: The minimum cost of a walk.
    """
    
    # Define the possible movements (up, down, left, right)
    movements = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    
    # Initialize the minimum and maximum possible costs
    min_cost = 0
    max_cost = max(max(row) for row in g)
    
    # Perform a binary search to find the minimum cost
    while min_cost < max_cost:
        mid_cost = (min_cost + max_cost) // 2
        
        # Check if it's possible to reach the bottom-right cell with a cost of mid_cost
        if can_reach_bottom_right(h, w, g, mid_cost, movements):
            # If it's possible, update the maximum cost
            max_cost = mid_cost
        else:
            # If it's not possible, update the minimum cost
            min_cost = mid_cost + 1
    
    return min_cost

def can_reach_bottom_right(h, w, g, max_cost, movements):
    """
    Check if it's possible to reach the bottom-right cell with a cost of max_cost.
    
    :param h: The number of rows in the grid.
    :param w: The number of columns in the grid.
    :param g: A 2D list representing the grid, where g[r][c] is the height of the cell at row r and column c.
    :param max_cost: The maximum cost allowed.
    :param movements: A list of possible movements (up, down, left, right).
    :return: True if it's possible to reach the bottom-right cell, False otherwise.
    """
    
    # Create a visited set to keep track of visited cells
    visited = set()
    
    # Create a queue for BFS and add the top-left cell
    queue = deque([(0, 0)])
    visited.add((0, 0))
    
    while queue:
        r, c = queue.popleft()
        
        # If the current cell is the bottom-right cell, return True
        if r == h - 1 and c == w - 1:
            return True
        
        # Explore the neighbors of the current cell
        for dr, dc in movements:
            nr, nc = r + dr, c + dc
            
            # Check if the neighbor is within the grid boundaries and has a height less than or equal to max_cost
            if (0 <= nr < h and 0 <= nc < w and g[nr][nc] <= max_cost and (nr, nc) not in visited):
                queue.append((nr, nc))
                visited.add((nr, nc))
    
    # If the bottom-right cell is not reachable, return False
    return False

def main():
    # Read the input
    h, w = map(int, sys.stdin.readline().split())
    g = [list(map(int, sys.stdin.readline().split())) for _ in range(h)]
    
    # Find and print the minimum cost
    min_cost = min_cost_walk(h, w, g)
    sys.stdout.write(str(min_cost) + "\n")

if __name__ == "__main__":
    main()
```