```python
import sys
import heapq

def min_cost_walk(h, w, grid):
    """
    Find the minimum cost to walk from the top-left cell to the bottom-right cell.
    
    Args:
    h (int): The number of rows in the grid.
    w (int): The number of columns in the grid.
    grid (list): A 2D list representing the grid, where each cell contains a height value.
    
    Returns:
    int: The minimum cost to walk from the top-left cell to the bottom-right cell.
    """
    
    # Define the possible movements (up, down, left, right)
    movements = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    
    # Initialize the queue with the top-left cell
    queue = [(grid[0][0], 0, 0)]
    
    # Initialize a set to keep track of visited cells
    visited = set((0, 0))
    
    while queue:
        # Get the cell with the minimum cost from the queue
        cost, x, y = heapq.heappop(queue)
        
        # If this is the bottom-right cell, return the cost
        if x == h - 1 and y == w - 1:
            return cost
        
        # Explore the neighbors of the current cell
        for dx, dy in movements:
            nx, ny = x + dx, y + dy
            
            # Check if the neighbor is within the grid boundaries
            if 0 <= nx < h and 0 <= ny < w:
                # Calculate the new cost
                new_cost = max(cost, grid[nx][ny])
                
                # If the neighbor has not been visited before, add it to the queue
                if (nx, ny) not in visited:
                    visited.add((nx, ny))
                    heapq.heappush(queue, (new_cost, nx, ny))
    
    # If there is no path to the bottom-right cell, return -1
    return -1

def main():
    # Read the input
    h, w = map(int, input().split())
    grid = [list(map(int, input().split())) for _ in range(h)]
    
    # Find the minimum cost
    min_cost = min_cost_walk(h, w, grid)
    
    # Print the result
    print(min_cost)

if __name__ == "__main__":
    main()
```