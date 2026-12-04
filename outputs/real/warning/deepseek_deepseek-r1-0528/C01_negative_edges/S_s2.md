
To solve this problem, we need to find the minimum battery required for a delivery drone to travel from station 1 to station n in a directed graph where each edge has a non-negative weight representing the battery consumption. The solution involves using Dijkstra's algorithm, which efficiently computes the shortest path in a graph with non-negative weights.

### Approach
1. **Problem Analysis**: The problem is modeled as a directed graph where stations are nodes and flight links are edges with associated weights (battery usage). The goal is to find the shortest path from node 1 to node n.
2. **Intuition**: Dijkstra's algorithm is suitable here because it efficiently finds the shortest path in graphs with non-negative edge weights by always expanding the least costly path first.
3. **Algorithm Selection**: 
   - **Graph Representation**: The graph is represented using adjacency lists where each node points to a list of tuples (neighbor, weight).
   - **Priority Queue**: A min-heap is used to process nodes in order of increasing distance from the start node.
   - **Distance Initialization**: The initial distance to all nodes is set to infinity except for the start node (station 1), which is set to 0.
   - **Processing Nodes**: For each node processed, its neighbors' distances are updated if a shorter path is found. The algorithm terminates early if the destination node (station n) is processed.
4. **Complexity Analysis**: 
   - **Time Complexity**: O(m log n) where m is the number of edges and n is the number of nodes. Each edge is processed once, and heap operations take logarithmic time.
   - **Space Complexity**: O(n + m) for storing the graph and distance array.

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
    
    heap = [(0, 1)]
    while heap:
        d, u = heapq.heappop(heap)
        if d != dist[u]:
            continue
        if u == n:
            break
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
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the number of stations (n) and flight links (m).
2. **Graph Construction**: The graph is built using adjacency lists where each entry for a node u contains tuples (v, w) representing an edge from u to v with weight w.
3. **Distance Initialization**: The distance array is initialized with infinity (a very large number) except for the start node (station 1), which is set to 0.
4. **Priority Queue Processing**: The min-heap starts with the initial node (0, 1). For each node processed, if it's the destination (station n), the loop breaks early. Otherwise, each neighbor's distance is updated if a shorter path is found via the current node.
5. **Output Result**: After processing, if the distance to station n remains infinity, it means the station is unreachable, and -1 is printed. Otherwise, the computed shortest distance is printed.

This approach efficiently computes the minimal battery usage by leveraging Dijkstra's algorithm, ensuring optimal performance even for the upper constraint limits.