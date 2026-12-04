```python
import sys
import heapq

def read_ints():
    return list(map(int, sys.stdin.readline().split()))

def read_int():
    return int(sys.stdin.readline())

def main():
    h, w = read_ints()
    grid = [read_ints() for _ in range(h)]

    # Define the possible movements (up, down, left, right)
    movements = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    # Create a priority queue to store the cells to be processed
    queue = [(grid[0][0], 0, 0)]

    # Create a 2D array to store the minimum cost to reach each cell
    cost = [[float('inf')] * w for _ in range(h)]
    cost[0][0] = grid[0][0]

    while queue:
        current_cost, x, y = heapq.heappop(queue)

        # If the current cell is the bottom-right cell, print the cost and exit
        if x == h - 1 and y == w - 1:
            print(current_cost)
            return

        # Process the neighbors of the current cell
        for dx, dy in movements:
            nx, ny = x + dx, y + dy

            # Check if the neighbor is within the grid boundaries
            if 0 <= nx < h and 0 <= ny < w:
                # Calculate the new cost to reach the neighbor
                new_cost = current_cost + grid[nx][ny]

                # If the new cost is less than the current cost, update the cost and push the neighbor to the queue
                if new_cost < cost[nx][ny]:
                    cost[nx][ny] = new_cost
                    heapq.heappush(queue, (new_cost, nx, ny))

if __name__ == "__main__":
    main()
```