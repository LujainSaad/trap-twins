To solve this problem, we need to find the minimum battery required for a delivery drone to travel from station 1 to station n through a directed graph with weighted edges. The solution involves using Dijkstra's algorithm, which efficiently computes the shortest path in a graph with non-negative edge weights.

### Approach
1. **Problem Analysis**: The problem involves finding the shortest path from station 1 to station n in a directed graph where each edge has a non-negative weight representing battery usage. The solution must handle cases where no path exists by returning -1.
2. **Graph Representation**: The graph is represented using adjacency lists. To optimize, we preprocess the edges to store only the minimum weight for each directed edge between any two stations. This reduces redundant processing during the shortest path computation.
3. **Dijkstra's Algorithm**: This algorithm is chosen because it efficiently computes the shortest path in graphs with non-negative weights. The algorithm uses a priority queue (min-heap) to process nodes in order of increasing path weight, ensuring the first time a node is processed, its shortest path is found.
4. **Complexity Analysis**: 
   - **Preprocessing**: Reading and preprocessing the edges takes O(m) time, where m is the number of edges.
   - **Dijkstra's Algorithm**: With a priority queue, the time complexity is O(m log n), where n is the number of nodes. Given the constraints (n ≤ 2000, m ≤ 5000), this approach is efficient.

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
    min_edges = [dict() for _ in range(n)]
    index = 2
    for _ in range(m):
        u = int(data[index]) - 1
        v = int(data[index+1]) - 1
        w = int(data[index+2])
        index += 3
        if v in min_edges[u]:
            if w < min_edges[u][v]:
                min_edges[u][v] = w
        else:
            min_edges[u][v] = w

    graph = []
    for u in range(n):
        adj_list = []
        for v, w in min_edges[u].items():
            adj_list.append((v, w))
        graph.append(adj_list)
    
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
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the number of stations (n) and flight links (m).
2. **Edge Preprocessing**: For each flight link, the edges are stored in dictionaries where each key-value pair represents a destination station and the minimum battery usage to reach it from the source station. This ensures only the minimum weight is retained for any directed edge.
3. **Graph Construction**: The preprocessed edges are converted into adjacency lists for efficient traversal during the shortest path computation.
4. **Dijkstra's Algorithm**: 
   - **Initialization**: The starting station (station 1) is initialized with a distance of 0. All other stations start with an infinite distance.
   - **Priority Queue Processing**: The algorithm processes each node by extracting the node with the smallest current distance. For each neighbor, it updates the distance if a shorter path is found and pushes the updated distance into the queue.
5. **Output**: After processing all nodes, the distance to the target station (station n) is printed. If it remains infinite, -1 is printed indicating no path exists.

This approach efficiently computes the shortest path using preprocessing to minimize redundant edge checks and Dijkstra's algorithm for optimal pathfinding in graphs with non-negative weights.