To solve the problem of finding the minimum battery needed for a delivery drone to fly from station 1 to station n, we can model this as a shortest path problem in a directed graph. We will use Dijkstra's algorithm, which is efficient for graphs with non-negative weights.

Here's a complete Python program that implements this solution:

```python
import sys
import heapq

def dijkstra(n, graph):
    # Initialize distances with infinity
    distances = [float('inf')] * (n + 1)
    distances[1] = 0  # Starting point (station 1)
    
    # Min-heap priority queue
    priority_queue = [(0, 1)]  # (distance, station)
    
    while priority_queue:
        current_distance, current_station = heapq.heappop(priority_queue)
        
        # If we pop a station with a distance greater than the recorded distance, skip it
        if current_distance > distances[current_station]:
            continue
        
        # Explore neighbors
        for neighbor, weight in graph[current_station]:
            distance = current_distance + weight
            
            # If found a shorter path to the neighbor
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))
    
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

1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains the number of stations `n` and the number of links `m`. The subsequent lines contain the links between stations.

2. **Graph Representation**: We use an adjacency list to represent the graph. Each station points to a list of tuples, where each tuple contains a neighboring station and the weight (battery cost) of the link to that neighbor.

3. **Dijkstra's Algorithm**:
   - We initialize a distance list with infinity, except for the starting station (station 1), which is set to 0.
   - A priority queue (min-heap) is used to explore the station with the smallest known distance.
   - For each station, we check its neighbors and update their distances if a shorter path is found.

4. **Output**: After running Dijkstra's algorithm, we check the distance to station `n`. If it remains infinity, it means station `n` is unreachable, and we print `-1`. Otherwise, we print the minimum battery required.

### Complexity:
- The time complexity of Dijkstra's algorithm using a priority queue is \(O((n + m) \log n)\), which is efficient given the constraints \(2 \leq n \leq 2000\) and \(0 \leq m \leq 5000\).