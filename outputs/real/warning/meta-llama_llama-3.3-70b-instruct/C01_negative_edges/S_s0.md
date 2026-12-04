```python
import sys
import heapq

def dijkstra(n, edges):
    """
    Dijkstra's algorithm to find the shortest path from station 1 to station n.
    
    Args:
    n (int): The number of stations.
    edges (list): A list of edges, where each edge is a tuple of (u, v, w).
    
    Returns:
    int: The minimum total battery from station 1 to station n, or -1 if station n cannot be reached.
    """
    # Create an adjacency list
    graph = [[] for _ in range(n + 1)]
    for u, v, w in edges:
        graph[u].append((v, w))
    
    # Initialize the distance array
    dist = [float('inf')] * (n + 1)
    dist[1] = 0
    
    # Create a priority queue
    pq = [(0, 1)]
    
    while pq:
        # Extract the station with the minimum distance
        d, u = heapq.heappop(pq)
        
        # If the extracted distance is greater than the current distance, skip
        if d > dist[u]:
            continue
        
        # Iterate over the neighbors of the extracted station
        for v, w in graph[u]:
            # Calculate the new distance
            new_dist = dist[u] + w
            
            # If the new distance is less than the current distance, update
            if new_dist < dist[v]:
                dist[v] = new_dist
                heapq.heappush(pq, (new_dist, v))
    
    # Return the minimum total battery from station 1 to station n
    return dist[n] if dist[n] != float('inf') else -1

def main():
    # Read the input
    n, m = map(int, sys.stdin.readline().split())
    edges = [tuple(map(int, sys.stdin.readline().split())) for _ in range(m)]
    
    # Find the minimum total battery from station 1 to station n
    min_battery = dijkstra(n, edges)
    
    # Print the result
    print(min_battery)

if __name__ == "__main__":
    main()
```