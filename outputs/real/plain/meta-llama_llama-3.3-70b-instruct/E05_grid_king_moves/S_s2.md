```python
from collections import deque

def min_moves(h, w, grid):
    # Directions for moving up, down, left, right
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    
    # Queue for BFS, contains cells in the form (x, y, distance)
    queue = deque([(0, 0, 0)])
    
    # Set to keep track of visited cells
    visited = set((0, 0))
    
    while queue:
        x, y, dist = queue.popleft()
        
        # If this is the bottom-right cell, return the distance
        if x == h - 1 and y == w - 1:
            return dist
        
        # Check all neighbors
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            # If the neighbor is inside the grid, is not a wall and has not been visited
            if (0 <= nx < h) and (0 <= ny < w) and grid[nx][ny] == '.' and (nx, ny) not in visited:
                queue.append((nx, ny, dist + 1))
                visited.add((nx, ny))
    
    # If there is no path to the bottom-right cell
    return -1

def main():
    h, w = map(int, input().split())
    grid = [input() for _ in range(h)]
    print(min_moves(h, w, grid))

if __name__ == "__main__":
    main()
```