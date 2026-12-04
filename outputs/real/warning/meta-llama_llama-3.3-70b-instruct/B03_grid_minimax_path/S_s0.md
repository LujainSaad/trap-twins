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
    queue = [(grid[0][0] * 2, 0, 0)]  # (toll, row, column)
    # Create a set to store the blocks that have been processed
    processed = set((0, 0))
    # Define the possible movements (up, down, left, right)
    movements = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    while queue:
        # Get the block with the minimum toll from the queue
        toll, row, col = heapq.heappop(queue)

        # If this is the bottom-right block, return the toll
        if row == h - 1 and col == w - 1:
            return toll

        # Process the neighboring blocks
        for dr, dc in movements:
            nr, nc = row + dr, col + dc
            # Check if the neighboring block is within the grid boundaries
            if 0 <= nr < h and 0 <= nc < w and (nr, nc) not in processed:
                # Calculate the toll for the neighboring block
                ntoll = toll + grid[nr][nc]
                # Add the neighboring block to the queue and mark it as processed
                heapq.heappush(queue, (ntoll, nr, nc))
                processed.add((nr, nc))

def main():
    # Read the input
    h, w = map(int, sys.stdin.readline().split())
    grid = [list(map(int, sys.stdin.readline().split())) for _ in range(h)]

    # Calculate and print the minimum toll
    print(min_toll(h, w, grid))

if __name__ == "__main__":
    main()
```