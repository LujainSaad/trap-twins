To solve the problem of finding the minimum travel time from city 1 to city n in a directed graph represented by cities and roads, we can utilize Dijkstra's algorithm. This algorithm is efficient for graphs with non-negative weights, which fits our problem since the weights (travel times) are non-negative.

Here's a step-by-step breakdown of the approach:

1. **Graph Representation**: We'll represent the graph using an adjacency list, where each city points to a list of tuples containing the neighboring city and the travel time.

2. **Dijkstra's Algorithm**: We'll use a priority queue (min-heap) to always expand the least costly path first. We'll maintain a distance array initialized to infinity, except for the starting city (city 1), which will be initialized to 0.

3. **Processing Nodes**: For each city processed, we'll update the distances to its neighbors if a shorter path is found.

4. **Output**: After processing, if the distance to city n remains infinity, it means city n is unreachable, and we should return -1. Otherwise, we return the distance to city n.

Here is the complete Python program implementing the above logic:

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
            
            # Only consider this new path if it's better
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))
    
    return distances[n] if distances[n] != float('inf') else -1

def main():
    input = sys.stdin.read
    data = input().splitlines()
    
    # Read n and m
    n, m = map(int, data[0].split())
    
    # Create graph as an adjacency list
    graph = [[] for _ in range(n + 1)]
    
    # Read the edges
    for i in range(1, m + 1):
        u, v, w = map(int, data[i].split())
        graph[u].append((v, w))
    
    # Run Dijkstra's algorithm
    result = dijkstra(n, graph)
    
    # Print the result
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- **Input Handling**: We read all input at once and split it into lines for processing.
- **Graph Construction**: We build the adjacency list from the input edges.
- **Dijkstra's Algorithm**: We maintain a priority queue to explore the least costly paths first and update distances accordingly.
- **Output**: Finally, we check the distance to city n and print the result.

This implementation efficiently finds the shortest path in a directed graph with the constraints provided.