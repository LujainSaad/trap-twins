
To solve this problem, we need to find the minimum battery required for a delivery drone to travel from station 1 to station n through a directed graph with weighted edges. The solution involves using Dijkstra's algorithm, which efficiently computes the shortest path in a graph with non-negative edge weights.

### Approach
1. **Problem Analysis**: The problem is modeled as a directed graph where each node represents a station and each directed edge represents a one-way flight link with a specific battery cost. The goal is to find the path from station 1 (node 0) to station n (node n-1) with the minimum total battery usage.
2. **Algorithm Selection**: Dijkstra's algorithm is chosen because it efficiently finds the shortest path in graphs with non-negative edge weights. The algorithm uses a priority queue to process nodes in order of increasing path cost, ensuring that once a node is processed, its shortest path is determined.
3. **Complexity Analysis**: The algorithm processes each node and edge once. With a priority queue, each insertion and extraction operation is O(log n), leading to an overall time complexity of O(m log n), where n is the number of nodes and m is the number of edges. This is efficient given the constraints (n ≤ 2000, m ≤ 5000).
4. **Handling Unreachable Nodes**: If station n is unreachable from station 1, the algorithm outputs -1. This is managed by initializing all distances to a large value (infinity) and checking if the distance to station n remains infinity after processing.

### Solution Code
```python
import heapq

def main():
    import sys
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
        u0 = u - 1
        v0 = v - 1
        graph[u0].append((v0, w))
    
    INF = 10**18
    dist = [INF] * n
    dist[0] = 0
    heap = [(0, 0)]
    
    while heap:
        d, u = heapq.heappop(heap)
        if d != dist[u]:
            continue
        for v, w in graph[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(heap, (nd, v))
    
    print(dist[n-1] if dist[n-1] != INF else -1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the number of stations (n) and flight links (m). Subsequent lines represent the directed edges with their battery costs.
2. **Graph Construction**: The graph is represented as an adjacency list where each entry stores the destination station and the battery cost for each outgoing edge from a station.
3. **Dijkstra's Algorithm**: 
   - **Initialization**: The distance to station 1 (node 0) is set to 0, and all other distances are initialized to infinity (a large number, 10^18).
   - **Priority Queue Processing**: The algorithm processes nodes in order of increasing distance. For each node, it checks all outgoing edges and updates the distances to neighboring nodes if a shorter path is found.
4. **Output Result**: After processing all nodes, the distance to station n (node n-1) is checked. If it remains infinity, the output is -1 (unreachable); otherwise, the computed distance is printed.

This approach efficiently computes the minimum battery usage for the drone's path using Dijkstra's algorithm, optimized with a priority queue for handling non-negative edge weights. The solution handles edge cases such as unreachable destinations and large input sizes effectively.