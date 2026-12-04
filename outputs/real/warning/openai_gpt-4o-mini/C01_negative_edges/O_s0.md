To solve the problem of finding the minimum travel time from city 1 to city n using the given one-way roads, we can utilize Dijkstra's algorithm. This algorithm is well-suited for finding the shortest path in graphs with non-negative weights, which fits our problem since the travel times (weights) are non-negative.

Here's a step-by-step breakdown of the approach:

1. **Graph Representation**: We'll represent the cities and roads using an adjacency list. Each city will have a list of tuples representing the destination city and the travel time.

2. **Dijkstra's Algorithm**: We'll implement Dijkstra's algorithm using a priority queue (min-heap) to efficiently get the next city with the smallest travel time. We'll maintain a list of minimum travel times initialized to infinity, except for the starting city (city 1), which will be initialized to 0.

3. **Processing the Graph**: For each city, we'll explore its neighbors (connected cities) and update their travel times if we find a shorter path through the current city.

4. **Output the Result**: After processing all reachable cities, we'll check the travel time to city n. If it remains infinity, it means city n is unreachable, and we should return -1. Otherwise, we'll return the computed minimum travel time.

Here's the complete Python program implementing the above logic:

```python
import sys
import heapq

def dijkstra(n, graph):
    # Initialize distances with infinity
    distances = [float('inf')] * (n + 1)
    distances[1] = 0  # Starting point (city 1)
    
    # Min-heap priority queue
    priority_queue = [(0, 1)]  # (distance, city)
    
    while priority_queue:
        current_distance, current_city = heapq.heappop(priority_queue)
        
        # If we pop a city with a distance greater than the recorded distance, skip it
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
    
    n, m = map(int, data[0].split())
    
    # Create the graph as an adjacency list
    graph = [[] for _ in range(n + 1)]
    
    for i in range(1, m + 1):
        u, v, w = map(int, data[i].split())
        graph[u].append((v, w))
    
    # Get the minimum travel time from city 1 to city n
    result = dijkstra(n, graph)
    
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read the input and construct the graph as an adjacency list.
- The `dijkstra` function implements the Dijkstra's algorithm to find the shortest path from city 1 to city n.
- We use a priority queue to efficiently get the next city to process based on the shortest known distance.
- Finally, we print the result, which is either the minimum travel time or -1 if city n is unreachable.

This solution efficiently handles the constraints provided and should work well within the limits specified in the problem statement.