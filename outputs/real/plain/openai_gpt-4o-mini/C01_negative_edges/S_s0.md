To solve the problem of finding the minimum battery needed for a delivery drone to fly from station 1 to station n using one-way flight links, we can model this as a shortest path problem in a directed graph. The Dijkstra's algorithm is suitable for this task since it efficiently finds the shortest path in graphs with non-negative weights.

Here's a complete Python program that implements this solution:

```python
import sys
import heapq

def dijkstra(n, graph):
    # Distance array initialized to infinity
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
    
    n, m = map(int, data[0].split())
    
    # Create a graph as an adjacency list
    graph = [[] for _ in range(n + 1)]
    
    for i in range(1, m + 1):
        u, v, w = map(int, data[i].split())
        graph[u].append((v, w))
    
    # Get the minimum battery needed
    result = dijkstra(n, graph)
    
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Reading**: The program reads all input at once and splits it into lines. The first line contains the number of stations `n` and the number of flight links `m`. The subsequent lines contain the details of each flight link.

2. **Graph Representation**: We represent the graph using an adjacency list, where `graph[u]` contains a list of tuples `(v, w)` representing a flight from station `u` to station `v` with a battery cost of `w`.

3. **Dijkstra's Algorithm**:
   - We initialize a distance array `distances` with infinity, except for the starting station (station 1), which is set to 0.
   - We use a priority queue (min-heap) to explore the stations with the least battery cost first.
   - For each station, we check its neighbors and update their distances if a shorter path is found.

4. **Output**: Finally, we check the distance to station `n`. If it remains infinity, it means station `n` is unreachable, and we print `-1`. Otherwise, we print the minimum battery required.

This program efficiently computes the required result even for the upper limits of the input constraints.