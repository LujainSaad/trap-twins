Here's a complete Python program that solves the problem of finding the minimum travel time from city 1 to city n using Dijkstra's algorithm. This algorithm is well-suited for graphs with non-negative weights, which fits the constraints of this problem.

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
    
    n, m = map(int, data[0].split())
    
    # Create graph as an adjacency list
    graph = [[] for _ in range(n + 1)]
    
    for i in range(1, m + 1):
        u, v, w = map(int, data[i].split())
        graph[u].append((v, w))
    
    # Find the minimum travel time from city 1 to city n
    result = dijkstra(n, graph)
    
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation:

1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains the number of cities `n` and the number of roads `m`. The subsequent lines describe the roads.

2. **Graph Representation**: The graph is represented as an adjacency list, where `graph[u]` contains a list of tuples `(v, w)` representing a road from city `u` to city `v` with a travel time of `w`.

3. **Dijkstra's Algorithm**:
   - A priority queue (min-heap) is used to efficiently get the next city with the smallest known distance.
   - The distances from city 1 to all other cities are initialized to infinity, except for the starting city (city 1), which is set to 0.
   - The algorithm explores each city, updating the distances to its neighbors if a shorter path is found.

4. **Output**: After running Dijkstra's algorithm, the program checks the distance to city `n`. If it remains infinity, it means city `n` is unreachable, and the program outputs `-1`. Otherwise, it outputs the minimum travel time.

### Complexity:
- The time complexity of Dijkstra's algorithm using a priority queue is \(O((n + m) \log n)\), which is efficient given the constraints \(2 \leq n \leq 2000\) and \(0 \leq m \leq 5000\).