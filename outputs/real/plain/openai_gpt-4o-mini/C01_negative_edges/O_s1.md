To solve the problem of finding the minimum time to travel from city 1 to city n in a directed graph represented by cities and one-way roads, we can use Dijkstra's algorithm. This algorithm is efficient for graphs with non-negative weights, which fits our problem since the travel times (weights) are non-negative.

Here's a complete Python program that implements this solution:

```python
import sys
import heapq

def dijkstra(n, graph):
    # Initialize distances with infinity
    distances = [float('inf')] * (n + 1)
    distances[1] = 0  # Distance to the starting city (city 1) is 0
    priority_queue = [(0, 1)]  # (distance, city)

    while priority_queue:
        current_distance, current_city = heapq.heappop(priority_queue)

        # If we pop a city and its distance is greater than the recorded distance, skip it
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
    
    n, m = map(int, data[0].split())
    graph = [[] for _ in range(n + 1)]

    for i in range(1, m + 1):
        u, v, w = map(int, data[i].split())
        graph[u].append((v, w))

    result = dijkstra(n, graph)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Reading**: The program reads all input at once and splits it into lines. The first line contains the number of cities `n` and the number of roads `m`. The subsequent lines contain the roads with their respective weights.

2. **Graph Representation**: We use an adjacency list to represent the graph. Each city points to a list of tuples, where each tuple contains a neighboring city and the weight of the road to that city.

3. **Dijkstra's Algorithm**:
   - We initialize a list `distances` to keep track of the minimum distance from city 1 to each city, starting with infinity for all cities except city 1, which is set to 0.
   - A priority queue (min-heap) is used to efficiently get the next city with the smallest distance.
   - For each city, we explore its neighbors and update their distances if a shorter path is found.

4. **Output**: After running Dijkstra's algorithm, we check the distance to city `n`. If it remains infinity, it means city `n` is unreachable, and we print `-1`. Otherwise, we print the minimum distance.

### Complexity:
- The time complexity of Dijkstra's algorithm using a priority queue is \(O((n + m) \log n)\), which is efficient given the constraints \(2 \leq n \leq 2000\) and \(0 \leq m \leq 5000\).