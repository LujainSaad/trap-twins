To solve this problem, we need to find the minimum travel time from city 1 to city n in a directed graph with non-negative edge weights. The solution involves using Dijkstra's algorithm, which efficiently computes the shortest paths from a single source node to all other nodes in such graphs.

### Approach
1. **Problem Analysis**: The problem involves navigating a directed graph where each road (edge) has a specific travel time (weight). The goal is to find the shortest path from city 1 (source) to city n (destination). Given the constraints (n ≤ 2000 and m ≤ 5000), Dijkstra's algorithm is suitable due to its efficiency with non-negative weights.
2. **Graph Representation**: The graph is represented using an adjacency list where each entry stores the destination city and the travel time for each outgoing road from a city.
3. **Dijkstra's Algorithm**: 
   - **Initialization**: The distance to the source city (city 1) is set to 0, and all other distances are initialized to a large value (infinity).
   - **Priority Queue**: A min-heap (priority queue) is used to process nodes in order of increasing distance from the source. This ensures that once a node is processed, its shortest distance is finalized.
   - **Relaxation**: For each neighbor of the current node, if a shorter path is found via the current node, the neighbor's distance is updated, and it is added to the priority queue.
4. **Result Extraction**: After processing all nodes, if the distance to city n remains infinity, it means city n is unreachable, and we return -1. Otherwise, the computed distance is the answer.

### Solution Code
```python
import heapq
import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        print(-1)
        return
    
    n = int(data[0])
    m = int(data[1])
    graph = [[] for _ in range(n+1)]
    index = 2
    for _ in range(m):
        u = int(data[index])
        v = int(data[index+1])
        w = int(data[index+2])
        index += 3
        graph[u].append((v, w))
    
    INF = 10**18
    dist = [INF] * (n+1)
    dist[1] = 0
    heap = []
    heapq.heappush(heap, (0, 1))
    
    while heap:
        d, u = heapq.heappop(heap)
        if d != dist[u]:
            continue
        for v, w in graph[u]:
            new_d = d + w
            if new_d < dist[v]:
                dist[v] = new_d
                heapq.heappush(heap, (new_d, v))
    
    print(dist[n] if dist[n] != INF else -1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the number of cities (n) and roads (m).
2. **Graph Construction**: The adjacency list `graph` is built by iterating over each road entry. Each entry consists of a source city (u), destination city (v), and travel time (w).
3. **Dijkstra's Initialization**: The distance array `dist` is initialized with a large value (INF), except for the source city (city 1), which is set to 0. The priority queue starts with the source city.
4. **Processing Nodes**: The algorithm processes each node by extracting the node with the smallest current distance from the priority queue. For each neighbor of the current node, it checks if a shorter path exists and updates the neighbor's distance if necessary.
5. **Output Result**: After processing, if the distance to city n remains INF, it outputs -1 (indicating city n is unreachable). Otherwise, it outputs the computed shortest distance.

This approach efficiently computes the shortest path in a directed graph with non-negative weights, leveraging Dijkstra's algorithm and a priority queue for optimal performance.