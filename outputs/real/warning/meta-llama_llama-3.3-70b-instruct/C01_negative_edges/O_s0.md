```python
import sys
import heapq

def dijkstra(n, roads):
    """
    Dijkstra's algorithm to find the minimum time to travel from city 1 to city n.

    Args:
    n (int): The number of cities.
    roads (list): A list of one-way roads, where each road is represented as a tuple (u, v, w).

    Returns:
    int: The minimum time to travel from city 1 to city n, or -1 if city n cannot be reached.
    """
    # Create an adjacency list to represent the graph
    graph = [[] for _ in range(n + 1)]
    for u, v, w in roads:
        graph[u].append((v, w))

    # Initialize the distance array with infinity for all cities except city 1
    distance = [float('inf')] * (n + 1)
    distance[1] = 0

    # Create a priority queue to store the cities to be processed
    pq = [(0, 1)]

    while pq:
        # Extract the city with the minimum distance from the priority queue
        curr_dist, curr_city = heapq.heappop(pq)

        # If the current city is city n, return the minimum distance
        if curr_city == n:
            return curr_dist

        # If the current distance is greater than the already known distance, skip this city
        if curr_dist > distance[curr_city]:
            continue

        # Iterate over all the neighboring cities of the current city
        for neighbor, weight in graph[curr_city]:
            # Calculate the new distance to the neighboring city
            new_dist = curr_dist + weight

            # If the new distance is less than the already known distance, update the distance and push the neighboring city to the priority queue
            if new_dist < distance[neighbor]:
                distance[neighbor] = new_dist
                heapq.heappush(pq, (new_dist, neighbor))

    # If city n cannot be reached, return -1
    return -1

def main():
    # Read the input from standard input
    n, m = map(int, sys.stdin.readline().split())
    roads = [tuple(map(int, sys.stdin.readline().split())) for _ in range(m)]

    # Find the minimum time to travel from city 1 to city n
    min_time = dijkstra(n, roads)

    # Print the minimum time to standard output
    print(min_time)

if __name__ == "__main__":
    main()
```