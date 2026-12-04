To solve this problem, we need to find the minimum battery required for a delivery drone to travel from station 1 to station n in a directed graph where each edge has a non-negative weight. The solution involves using Dijkstra's algorithm, which efficiently computes the shortest path in a graph with non-negative edge weights.

### Approach
1. **Problem Analysis**: The problem is modeled as a directed graph where stations are nodes and flight links are directed edges with battery usage as weights. The goal is to find the shortest path from node 1 to node n.
2. **Algorithm Selection**: Dijkstra's algorithm is chosen because it efficiently finds the shortest path in graphs with non-negative edge weights. The algorithm uses a priority queue (min-heap) to process nodes in order of increasing path weight.
3. **Complexity Analysis**: 
   - **Time Complexity**: O(m log n) where m is the number of edges and n is the number of nodes. Each edge is processed once, and heap operations take logarithmic time.
   - **Space Complexity**: O(n + m) for storing the graph and distance array.
4. **Implementation Steps**:
   - Read input values for the number of nodes (n) and edges (m).
   - Construct an adjacency list to represent the graph.
   - Initialize a distance array with infinity except for the starting node (node 1), which is set to 0.
   - Use a min-heap to process nodes, updating distances to neighboring nodes if a shorter path is found.
   - After processing, if the distance to node n remains infinity, output -1; otherwise, output the computed distance.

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
    heap = [(0, 1)]
    
    while heap:
        d, u = heapq.heappop(heap)
        if d != dist[u]:
            continue
        for v, w in graph[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(heap, (nd, v))
    
    print(dist[n] if dist[n] != INF else -1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the number of nodes (n) and edges (m).
2. **Graph Construction**: An adjacency list `graph` is built where each entry contains tuples of neighboring nodes and the corresponding edge weights.
3. **Distance Initialization**: The distance array `dist` is initialized with a large value (infinity) except for the starting node (node 1), which is set to 0.
4. **Priority Queue Processing**: A min-heap is used to process nodes. The node with the smallest current distance is popped, and its neighbors' distances are updated if a shorter path is found.
5. **Result Output**: After processing all nodes, if the distance to node n remains infinity, it means the node is unreachable, and -1 is printed. Otherwise, the shortest distance to node n is printed.

This approach efficiently computes the shortest path using Dijkstra's algorithm, leveraging a priority queue for optimal performance, especially suitable for the given constraints.