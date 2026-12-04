To solve the problem of finding the minimum travel time from city 1 to city n using the provided one-way roads, we can model the cities and roads as a directed graph. The goal is to find the shortest path from the starting node (city 1) to the target node (city n).

Given the constraints, we can effectively use Dijkstra's algorithm, which is well-suited for graphs with non-negative weights. Here's a step-by-step breakdown of the approach:

1. **Graph Representation**: We'll represent the graph using an adjacency list where each city points to a list of tuples representing the destination city and the travel time.

2. **Dijkstra's Algorithm**: We'll use a priority queue (min-heap) to always expand the least costly node first. This will help us efficiently find the shortest path.

3. **Input Handling**: We'll read the number of cities and roads, followed by the details of each road.

4. **Output**: Finally, we'll print the minimum travel time from city 1 to city n, or -1 if city n is unreachable.

Here's the complete Python program implementing this approach:

```python
import sys
import heapq

def dijkstra(n, graph):
    # Distance array initialized to infinity
    distances = [float('inf')] * (n + 1)
    distances[1] = 0  # Starting point (city 1)
    
    # Min-heap priority queue
    priority_queue = [(0, 1)]  # (distance, city)
    
    while priority_queue:
        current_distance, current_city = heapq.heappop(priority_queue)
        
        # If we pop a city with a distance greater than the recorded distance, we skip it
        if current_distance > distances[current_city]:
            continue
        
        # Explore neighbors
        for neighbor, weight in graph[current_city]:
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
    
    # Create the graph as an adjacency list
    graph = [[] for _ in range(n + 1)]
    
    for i in range(1, m + 1):
        u, v, w = map(int, data[i].split())
        graph[u].append((v, w))
    
    # Get the minimum travel time from city 1 to city n
    result = dijkstra(n, graph)
    
    # Print the result
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We define the `dijkstra` function to compute the shortest path from city 1 to city n.
- We initialize the distances to infinity, except for the starting city (city 1), which is set to 0.
- We use a priority queue to explore the cities based on the shortest known distance.
- For each city, we update the distances to its neighbors if a shorter path is found.
- Finally, we check the distance to city n and print it, or -1 if city n is unreachable.

This solution efficiently handles the constraints provided and should perform well within the limits.