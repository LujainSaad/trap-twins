To solve the problem of finding the minimum battery needed for a delivery drone to fly from station 1 to station n using a directed graph representation of the stations and flight links, we can utilize Dijkstra's algorithm. This algorithm is well-suited for finding the shortest path in graphs with non-negative weights, which aligns perfectly with our problem constraints.

Here's the complete Python program that implements this solution:

```python
import sys
import heapq

def dijkstra(n, graph):
    # Priority queue for Dijkstra's algorithm
    pq = []
    # Distance array initialized to infinity
    distances = [float('inf')] * (n + 1)
    distances[1] = 0  # Starting point (station 1)
    
    # Push the starting point into the priority queue
    heapq.heappush(pq, (0, 1))  # (distance, station)
    
    while pq:
        current_distance, current_station = heapq.heappop(pq)
        
        # If we pop a station and its distance is greater than the recorded distance, we skip it
        if current_distance > distances[current_station]:
            continue
        
        # Explore neighbors
        for neighbor, weight in graph[current_station]:
            distance = current_distance + weight
            
            # If found a shorter path to the neighbor
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))
    
    return distances[n] if distances[n] != float('inf') else -1

def main():
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and m
    n, m = map(int, data[0].split())
    
    # Create a graph as an adjacency list
    graph = [[] for _ in range(n + 1)]
    
    # Read the edges
    for i in range(1, m + 1):
        u, v, w = map(int, data[i].split())
        graph[u].append((v, w))
    
    # Get the minimum battery needed
    result = dijkstra(n, graph)
    
    # Print the result
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains the number of stations `n` and the number of flight links `m`. The subsequent lines describe the directed edges with their weights.

2. **Graph Representation**: We represent the graph using an adjacency list, where each station points to a list of tuples containing the destination station and the battery cost.

3. **Dijkstra's Algorithm**:
   - We initialize a priority queue (min-heap) to keep track of the station with the minimum distance found so far.
   - We maintain a `distances` list initialized to infinity, except for the starting station (station 1), which is set to 0.
   - We repeatedly extract the station with the smallest distance from the priority queue, explore its neighbors, and update their distances if a shorter path is found.

4. **Output**: After running Dijkstra's algorithm, we check the distance to station `n`. If it remains infinity, it means station `n` is unreachable, and we return -1. Otherwise, we return the minimum battery required.

### Complexity:
- The time complexity of Dijkstra's algorithm using a priority queue is \(O((n + m) \log n)\), which is efficient given the constraints \(n \leq 2000\) and \(m \leq 5000\).