To solve the problem of finding the minimum battery required for a delivery drone to fly from station 1 to station n using a directed graph, we can utilize Dijkstra's algorithm. This algorithm is well-suited for finding the shortest path in graphs with non-negative weights, which fits our scenario since battery usage (weights) is always non-negative.

Here's a complete Python program that implements this solution:

```python
import sys
import heapq

def dijkstra(n, graph):
    # Distance array initialized to infinity
    distances = [float('inf')] * (n + 1)
    distances[1] = 0  # Starting point (station 1)
    
    # Min-heap priority queue
    priority_queue = [(0, 1)]  # (battery used, station)
    
    while priority_queue:
        current_battery, current_station = heapq.heappop(priority_queue)
        
        # If we reach station n, return the battery used
        if current_station == n:
            return current_battery
        
        # If the current battery usage is greater than the recorded distance, skip
        if current_battery > distances[current_station]:
            continue
        
        # Explore neighbors
        for neighbor, weight in graph[current_station]:
            new_battery = current_battery + weight
            
            # If found a cheaper way to reach neighbor
            if new_battery < distances[neighbor]:
                distances[neighbor] = new_battery
                heapq.heappush(priority_queue, (new_battery, neighbor))
    
    # If we never reached station n, return -1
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
    
    # Get the minimum battery needed
    result = dijkstra(n, graph)
    
    # Print the result
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains the number of stations `n` and the number of flight links `m`. The subsequent lines contain the details of each flight link.

2. **Graph Representation**: The graph is represented as an adjacency list, where `graph[u]` contains a list of tuples `(v, w)` representing a directed edge from station `u` to station `v` with weight `w`.

3. **Dijkstra's Algorithm**:
   - We initialize a distance array `distances` to keep track of the minimum battery required to reach each station, starting with station 1 set to 0.
   - A priority queue (min-heap) is used to explore the station with the least battery usage first.
   - For each station, we check its neighbors and update their distances if a cheaper path is found.

4. **Output**: Finally, the program prints the minimum battery required to reach station `n`, or `-1` if it's unreachable.

### Complexity:
- The time complexity of Dijkstra's algorithm using a priority queue is \(O((m + n) \log n)\), which is efficient given the constraints \(n \leq 2000\) and \(m \leq 5000\).