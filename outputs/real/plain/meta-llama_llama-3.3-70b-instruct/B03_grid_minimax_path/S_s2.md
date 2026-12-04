```python
import sys
import heapq

def min_toll(h, w, grid):
    """
    Calculate the minimum toll to reach the bottom-right block from the top-left block.

    Args:
    h (int): The height of the grid.
    w (int): The width of the grid.
    grid (list): A 2D list representing the grid, where each cell contains the toll of the block.

    Returns:
    int: The minimum total toll the courier can pay.
    """
    # Create a priority queue to store the blocks to be processed, along with their tolls
    queue = [(grid[0][0], 0, 0)]  # (toll, row, column)
    # Create a set to store the blocks that have been processed
    processed = set((0, 0))
    # Create a dictionary to store the minimum toll to reach each block
    tolls = {(0, 0): grid[0][0]}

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
                # Calculate the toll to reach the neighbor through the current block
                new_toll = toll + grid[nr][nc]

                # If the neighbor has not been processed or the new toll is less than the previous toll
                if (nr, nc) not in processed or new_toll < tolls.get((nr, nc), float('inf')):
                    # Update the toll to reach the neighbor
                    tolls[(nr, nc)] = new_toll
                    # Add the neighbor to the queue
                    heapq.heappush(queue, (new_toll, nr, nc))
                    # Mark the neighbor as processed
                    processed.add((nr, nc))

    # If there is no path to the bottom-right block, return -1
    return -1

def main():
    # Read the input
    h, w = map(int, sys.stdin.readline().split())
    grid = [list(map(int, sys.stdin.readline().split())) for _ in range(h)]

    # Calculate and print the minimum toll
    print(min_toll(h, w, grid))

if __name__ == "__main__":
    main()
```