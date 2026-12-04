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
    queue = [(grid[0][0], 0, 0)]  # (toll, row, column)

    # Create a 2D list to store the minimum toll for each block
    min_tolls = [[float('inf')] * w for _ in range(h)]
    min_tolls[0][0] = grid[0][0]

    # Define the possible movements (up, down, left, right)
    movements = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    while queue:
        # Get the block with the minimum toll from the queue
        toll, row, col = heapq.heappop(queue)

        # If this block is the bottom-right block, return its toll
        if row == h - 1 and col == w - 1:
            return toll

        # Process the neighbors of the current block
        for movement in movements:
            new_row, new_col = row + movement[0], col + movement[1]

            # Check if the new block is within the grid boundaries
            if 0 <= new_row < h and 0 <= new_col < w:
                # Calculate the new toll
                new_toll = toll + grid[new_row][new_col]

                # If the new toll is less than the current minimum toll for the new block, update it
                if new_toll < min_tolls[new_row][new_col]:
                    min_tolls[new_row][new_col] = new_toll
                    heapq.heappush(queue, (new_toll, new_row, new_col))

    # If there is no path to the bottom-right block, return -1
    return -1

def main():
    # Read the input from standard input
    h, w = map(int, input().split())
    grid = [list(map(int, input().split())) for _ in range(h)]

    # Calculate and print the minimum toll
    min_toll_value = min_toll(h, w, grid)
    print(min_toll_value)

if __name__ == "__main__":
    main()
```