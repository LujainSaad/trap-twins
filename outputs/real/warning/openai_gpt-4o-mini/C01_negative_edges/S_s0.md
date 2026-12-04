To solve the problem of finding the minimum battery needed for a delivery drone to fly from station 1 to station n, we can model the stations and flight links as a directed graph. Each station represents a node, and each flight link represents a directed edge with a weight corresponding to the battery usage.

We can use Dijkstra's algorithm, which is efficient for finding the shortest path in graphs with non-negative weights. Given the constraints (up to 2000 stations and 5000 links), Dijkstra's algorithm is suitable for this problem.

Here's a complete Python program that implements this approach:

```python
import sys
import heapq

def dijkstra(n, graph):
    # Initialize distances with infinity
    distances = [float('inf')] * (n + 1)
    distances[1] = 0  # Starting point (station 1)
    
    # Priority queue for Dijkstra's algorithm
    priority_queue = [(0, 1)]  # (cost, station)
    
    while priority_queue:
        current_cost, current_station = heapq.heappop(priority_queue)
        
        # If we reach station n, we can return the cost
        if current_station == n:
            return current_cost
        
        # If the cost is greater than the recorded distance, skip
        if current_cost > distances[current_station]:
            continue
        
        # Explore neighbors
        for neighbor, weight in graph[current_station]:
            new_cost = current_cost + weight
            
            # If found a cheaper way to the neighbor
            if new_cost < distances[neighbor]:
                distances[neighbor] = new_cost
                heapq.heappush(priority_queue, (new_cost, neighbor))
    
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
        graph[u].append((v, w))  # Add directed edge u -> v with weight w
    
    # Calculate the minimum battery needed
    result = dijkstra(n, graph)
    
    # Print the result
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Handling**: The program reads all input at once and splits it into lines. The first line contains the number of stations `n` and the number of flight links `m`. The subsequent lines contain the details of each flight link.

2. **Graph Representation**: We use an adjacency list to represent the graph. Each station has a list of tuples where each tuple contains a neighboring station and the weight (battery usage) of the edge leading to that station.

3. **Dijkstra's Algorithm**: 
   - We initialize a list `distances` to keep track of the minimum battery required to reach each station, starting with station 1 having a distance of 0.
   - A priority queue (min-heap) is used to efficiently fetch the next station with the smallest accumulated battery cost.
   - For each station, we explore its neighbors and update their distances if a cheaper path is found.

4. **Output**: After running Dijkstra's algorithm, we check the distance to station `n`. If it remains infinity, it means station `n` is unreachable, and we print `-1`. Otherwise, we print the minimum battery required.

This program efficiently computes the desired result while adhering to the constraints provided.