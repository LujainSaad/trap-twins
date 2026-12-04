```python
import sys
import heapq

def main():
    h, w = map(int, sys.stdin.readline().split())
    g = [list(map(int, sys.stdin.readline().split())) for _ in range(h)]

    # Initialize distances with infinity
    distances = [[float('inf')] * w for _ in range(h)]
    distances[0][0] = g[0][0] * 2  # Start with the toll of the start block twice

    # Priority queue to store blocks to visit, with their current shortest distance
    pq = [(distances[0][0], 0, 0)]

    # Possible movements (up, down, left, right)
    movements = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    while pq:
        current_distance, r, c = heapq.heappop(pq)

        # If the current distance is greater than the already known distance, skip
        if current_distance > distances[r][c]:
            continue

        # Visit all neighbors
        for dr, dc in movements:
            nr, nc = r + dr, c + dc

            # Check if the neighbor is within the grid
            if 0 <= nr < h and 0 <= nc < w:
                # Calculate the new distance
                new_distance = current_distance + g[nr][nc]

                # If the new distance is less than the known distance, update
                if new_distance < distances[nr][nc]:
                    distances[nr][nc] = new_distance
                    heapq.heappush(pq, (new_distance, nr, nc))

    # Print the minimum total toll
    print(distances[-1][-1])

if __name__ == "__main__":
    main()
```