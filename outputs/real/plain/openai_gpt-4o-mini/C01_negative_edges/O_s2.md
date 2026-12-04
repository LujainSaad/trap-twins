Here is a complete Python program that solves the problem of finding the minimum travel time from city 1 to city n using Dijkstra's algorithm. This algorithm is suitable for graphs with non-negative weights, which fits the problem's constraints.

```python
import sys
import heapq

def dijkstra(n, graph):
    # Distance array initialized to infinity
    distances = [float('inf')] * (n + 1)
    distances[1] = 0  # Starting point (city 1)
    
    # Priority queue for Dijkstra's algorithm
    priority_queue = [(0, 1)]  # (distance, city)
    
    while priority_queue:
        current_distance, current_city = heapq.heappop(priority_queue)
        
        # If we pop a city with a distance greater than the recorded distance, we skip it
        if current_distance > distances[current_city]:
            continue
        
        # Explore neighbors
        for neighbor, weight in graph[current_city]:
            distance = current_distance + weight
            
            # Only consider this new path if it's better
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))
    
    # Return the distance to city n, or -1 if it's unreachable
    return distances[n] if distances[n] != float('inf') else -1

def main():
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and m
    n, m = map(int, data[0].split())
    
    # Create the graph as an adjacency list
    graph = [[] for _ in range(n + 1)]
    
    # Read the edges
    for i in range(1, m + 1):
        u, v, w = map(int, data[i].split())
        graph[u].append((v, w))
    
    # Find the minimum travel time from city 1 to city n
    result = dijkstra(n, graph)
    
    # Print the result
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Reading**: The program reads all input at once and splits it into lines. The first line contains the number of cities `n` and the number of roads `m`. The subsequent lines contain the roads defined by their start city `u`, end city `v`, and travel time `w`.

2. **Graph Representation**: The graph is represented as an adjacency list, where each city points to a list of tuples containing its neighboring cities and the corresponding travel times.

3. **Dijkstra's Algorithm**: 
   - A priority queue (min-heap) is used to efficiently get the next city with the smallest known distance.
   - The algorithm updates the shortest known distance to each city as it explores the graph.
   - If a shorter path to a neighboring city is found, it updates the distance and adds that city to the priority queue for further exploration.

4. **Output**: After running Dijkstra's algorithm, the program checks the distance to city `n`. If it remains as infinity, it means city `n` is unreachable, and the program outputs `-1`. Otherwise, it outputs the minimum travel time.

This program efficiently handles the constraints provided and should work well within the limits specified.