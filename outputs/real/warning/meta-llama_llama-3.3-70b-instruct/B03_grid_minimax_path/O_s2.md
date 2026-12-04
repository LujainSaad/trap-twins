```python
import sys
import heapq

def main():
    input = sys.stdin.readline
    h, w = map(int, input().split())
    grid = [list(map(int, input().split())) for _ in range(h)]

    # Define the possible movements (up, down, left, right)
    movements = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    # Initialize the distance matrix with infinity
    distance = [[float('inf')] * w for _ in range(h)]

    # Initialize the priority queue with the starting point
    pq = [(grid[0][0], 0, 0)]
    distance[0][0] = grid[0][0]

    while pq:
        # Extract the cell with the minimum distance from the priority queue
        dist, r, c = heapq.heappop(pq)

        # If the current cell is the destination, print the distance
        if r == h - 1 and c == w - 1:
            print(dist)
            return

        # Explore the neighbors of the current cell
        for dr, dc in movements:
            nr, nc = r + dr, c + dc

            # Check if the neighbor is within the grid boundaries
            if 0 <= nr < h and 0 <= nc < w:
                # Calculate the new distance to the neighbor
                new_dist = dist + grid[nr][nc]

                # If the new distance is less than the current distance, update it
                if new_dist < distance[nr][nc]:
                    distance[nr][nc] = new_dist
                    heapq.heappush(pq, (new_dist, nr, nc))

if __name__ == "__main__":
    main()
```