To solve this problem, we need to find the minimum travel time from city 1 to city n in a directed graph where each road has a non-negative travel time. The solution involves using Dijkstra's algorithm, which efficiently finds the shortest path in a graph with non-negative edge weights.

### Approach
1. **Problem Analysis**: The problem involves navigating a directed graph where each edge (road) has a specific travel time. The goal is to find the shortest path from city 1 to city n. Given the constraints (n ≤ 2000 and m ≤ 5000), Dijkstra's algorithm is suitable due to its O(m log n) time complexity.
2. **Graph Representation**: The graph is represented using an adjacency list where each node points to its neighbors along with the corresponding edge weights.
3. **Dijkstra's Algorithm**: 
   - **Initialization**: Start with city 1 (node 0 in 0-based indexing) and set its distance to 0. All other cities are initialized with a large number (infinity).
   - **Priority Queue**: Use a min-heap (priority queue) to always expand the node with the smallest known distance first.
   - **Relaxation**: For each neighbor of the current node, update the shortest known distance if a shorter path is found via the current node.
4. **Termination**: After processing all nodes, the distance to city n (node n-1) is output. If it remains infinity, output -1 indicating city n is unreachable.

### Solution Code
```python
import sys
import heapq

def main():
    data = sys.stdin.read().split()
    if not data:
        print(-1)
        return
    
    n = int(data[0])
    m = int(data[1])
    graph = [[] for _ in range(n)]
    
    index = 2
    for _ in range(m):
        u = int(data[index])
        v = int(data[index+1])
        w = int(data[index+2])
        index += 3
        graph[u-1].append((v-1, w))
    
    INF = 10**18
    dist = [INF] * n
    dist[0] = 0
    heap = [(0, 0)]
    
    while heap:
        d, node = heapq.heappop(heap)
        if d != dist[node]:
            continue
        for neighbor, weight in graph[node]:
            new_dist = d + weight
            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                heapq.heappush(heap, (new_dist, neighbor))
    
    print(dist[n-1] if dist[n-1] != INF else -1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the number of cities (n) and roads (m).
2. **Graph Construction**: The graph is built as an adjacency list where each entry stores the destination city and the travel time for each road.
3. **Dijkstra's Execution**: 
   - **Initialization**: The starting city (city 1) is initialized with a distance of 0. All other cities start with a distance of infinity.
   - **Heap Processing**: The algorithm processes nodes in order of increasing distance. For each node, it checks all outgoing roads to update the shortest known distances to neighboring cities.
   - **Distance Update**: If a shorter path to a neighbor is found, the distance is updated, and the neighbor is added to the heap for further processing.
4. **Output**: After processing all nodes, the distance to city n is printed. If city n remains unreachable (distance still infinity), -1 is printed.

This approach efficiently computes the shortest path using Dijkstra's algorithm, leveraging a priority queue for optimal node selection, ensuring optimal performance for the given problem constraints.