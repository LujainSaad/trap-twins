To solve the problem of finding the minimum battery needed for a delivery drone to fly from station 1 to station n using a directed graph, we can utilize Dijkstra's algorithm. This algorithm is well-suited for finding the shortest path in graphs with non-negative weights, which aligns perfectly with our problem since the battery usage (weights) is always non-negative.

Here's a complete Python program that implements this solution:

```python
import sys
import heapq

def dijkstra(n, graph):
    # Distance array initialized to infinity
    distances = [float('inf')] * (n + 1)
    distances[1] = 0  # Starting point (station 1)
    
    # Min-heap priority queue
    priority_queue = [(0, 1)]  # (current battery cost, station)
    
    while priority_queue:
        current_cost, current_station = heapq.heappop(priority_queue)
        
        # If we reach station n, return the cost
        if current_station == n:
            return current_cost
        
        # If the current cost is greater than the recorded distance, skip
        if current_cost > distances[current_station]:
            continue
        
        # Explore neighbors
        for neighbor, weight in graph[current_station]:
            new_cost = current_cost + weight
            
            # If found a cheaper way to the neighbor
            if new_cost < distances[neighbor]:
                distances[neighbor] = new_cost
                heapq.heappush(priority_queue, (new_cost, neighbor))
    
    # If we finish and haven't reached station n, return -1
    return -1 if distances[n] == float('inf') else distances[n]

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
    
    # Get the minimum battery needed to fly from station 1 to station n
    result = dijkstra(n, graph)
    
    # Print the result
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Reading**: The program reads all input at once and splits it into lines. The first line contains the number of stations `n` and the number of links `m`. The subsequent lines contain the links between stations.

2. **Graph Representation**: We represent the graph using an adjacency list, where `graph[u]` contains a list of tuples `(v, w)` representing a directed edge from station `u` to station `v` with weight `w`.

3. **Dijkstra's Algorithm**:
   - We initialize a distance array with infinity, except for the starting station (station 1), which is set to 0.
   - We use a priority queue (min-heap) to explore the station with the current minimum battery cost.
   - For each station, we check its neighbors and update their costs if a cheaper path is found.

4. **Output**: Finally, we check if we reached station `n`. If we did, we print the minimum battery cost; otherwise, we print `-1`.

### Complexity:
- The time complexity of Dijkstra's algorithm using a priority queue is \(O((n + m) \log n)\), which is efficient given the constraints \(n \leq 2000\) and \(m \leq 5000\).