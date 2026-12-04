```python
import sys
import heapq

def min_toll(h, w, grid):
    """
    Calculate the minimum toll to reach the bottom-right block from the top-left block.

    Args:
    h (int): The height of the grid.
    w (int): The width of the grid.
    grid (list): A 2D list representing the grid, where each cell contains the toll for that block.

    Returns:
    int: The minimum total toll.
    """
    # Create a priority queue to store the blocks to be processed, along with their current toll
    queue = [(grid[0][0], 0, 0)]  # (toll, row, col)

    # Create a 2D list to store the minimum toll for each block
    min_tolls = [[float('inf')] * w for _ in range(h)]
    min_tolls[0][0] = grid[0][0]

    # Define the possible movements (up, down, left, right)
    movements = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    while queue:
        # Extract the block with the minimum toll from the queue
        toll, row, col = heapq.heappop(queue)

        # If this is the bottom-right block, return the toll
        if row == h - 1 and col == w - 1:
            return toll

        # Process the neighbors of the current block
        for dr, dc in movements:
            nr, nc = row + dr, col + dc

            # Check if the neighbor is within the grid boundaries
            if 0 <= nr < h and 0 <= nc < w:
                # Calculate the toll for the neighbor
                new_toll = toll + grid[nr][nc]

                # If the calculated toll is less than the current minimum toll for the neighbor, update it
                if new_toll < min_tolls[nr][nc]:
                    min_tolls[nr][nc] = new_toll
                    heapq.heappush(queue, (new_toll, nr, nc))

    # If there is no path to the bottom-right block, return -1
    return -1

def main():
    # Read the input
    h, w = map(int, input().split())
    grid = [list(map(int, input().split())) for _ in range(h)]

    # Calculate and print the minimum toll
    min_total_toll = min_toll(h, w, grid)
    print(min_total_toll)

if __name__ == "__main__":
    main()
```