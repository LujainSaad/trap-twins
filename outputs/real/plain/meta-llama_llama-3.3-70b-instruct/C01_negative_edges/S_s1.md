```python
import sys
import heapq

def dijkstra(n, edges):
    """
    Dijkstra's algorithm to find the shortest path from station 1 to station n.
    
    Args:
    n (int): The number of stations.
    edges (list): A list of edges, where each edge is a tuple of (u, v, w) representing a link from station u to station v with weight w.
    
    Returns:
    int: The minimum total battery from station 1 to station n, or -1 if station n cannot be reached.
    """
    # Create an adjacency list representation of the graph
    graph = [[] for _ in range(n + 1)]
    for u, v, w in edges:
        graph[u].append((v, w))

    # Initialize the distance array with infinity for all stations except station 1
    distance = [float('inf')] * (n + 1)
    distance[1] = 0

    # Create a priority queue to store the stations to be processed
    pq = [(0, 1)]

    while pq:
        # Extract the station with the minimum distance from the priority queue
        curr_dist, curr_station = heapq.heappop(pq)

        # If the current station is station n, return the distance
        if curr_station == n:
            return curr_dist

        # If the current distance is greater than the already known distance, skip this station
        if curr_dist > distance[curr_station]:
            continue

        # Iterate over all the neighbors of the current station
        for neighbor, weight in graph[curr_station]:
            # Calculate the new distance to the neighbor
            new_dist = curr_dist + weight

            # If the new distance is less than the already known distance, update the distance and push the neighbor into the priority queue
            if new_dist < distance[neighbor]:
                distance[neighbor] = new_dist
                heapq.heappush(pq, (new_dist, neighbor))

    # If station n cannot be reached, return -1
    return -1

def main():
    # Read the input from standard input
    n, m = map(int, sys.stdin.readline().split())
    edges = [tuple(map(int, sys.stdin.readline().split())) for _ in range(m)]

    # Find the minimum total battery from station 1 to station n
    min_battery = dijkstra(n, edges)

    # Print the result to standard output
    print(min_battery)

if __name__ == "__main__":
    main()
```