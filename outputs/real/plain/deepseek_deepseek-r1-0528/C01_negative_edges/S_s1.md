To solve this problem, we need to find the minimum battery required for a delivery drone to travel from station 1 to station n in a directed graph where each edge represents a one-way flight link with a specific battery consumption. The solution involves efficiently computing the shortest path from station 1 to station n, considering the constraints of non-negative edge weights.

### Approach
1. **Problem Analysis**: The problem is essentially about finding the shortest path in a directed graph with non-negative edge weights. Given the constraints (n ≤ 2000 and m ≤ 5000), Dijkstra's algorithm is suitable because it efficiently handles such graphs with a time complexity of O(m log n).
2. **Algorithm Selection**: Dijkstra's algorithm is chosen because it guarantees the shortest path in graphs with non-negative weights. The algorithm uses a priority queue (min-heap) to process nodes in order of increasing distance from the start node.
3. **Implementation Steps**:
   - **Graph Representation**: The graph is represented using an adjacency list where each node points to a list of tuples (neighbor, weight).
   - **Distance Initialization**: An array `dist` is initialized with infinity (a very large number) except for the start node (station 1), which is set to 0.
   - **Priority Queue**: A min-heap is used to process nodes. The heap stores tuples (current distance, node).
   - **Processing Nodes**: For each node popped from the heap, the algorithm checks if the current distance matches the stored distance (to avoid outdated entries). If the popped node is the destination (station n), the loop breaks early. Otherwise, it relaxes all outgoing edges, updating distances if a shorter path is found.
   - **Result Extraction**: After processing, if the distance to station n remains infinity, it outputs -1 (indicating no path); otherwise, it outputs the computed distance.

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
        if u == n:
            break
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
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are `n` (number of stations) and `m` (number of flight links).
2. **Graph Construction**: The graph is built as an adjacency list where each station entry contains a list of tuples representing connected stations and the battery consumption for each link.
3. **Dijkstra's Algorithm**:
   - **Initialization**: The distance array `dist` is initialized with infinity, except for the starting station (1) which is set to 0.
   - **Heap Processing**: The min-heap starts with the initial node (station 1). The algorithm processes nodes by extracting the node with the smallest current distance.
   - **Relaxation**: For each neighbor of the current node, the algorithm checks if a shorter path exists via the current node. If so, it updates the neighbor's distance and pushes the updated distance into the heap.
4. **Early Termination**: If the destination node (station n) is reached during processing, the loop terminates early to save computation.
5. **Output**: The distance to station n is printed if reachable; otherwise, -1 is printed.

This approach efficiently computes the shortest path using Dijkstra's algorithm, leveraging a priority queue for optimal performance, and handles large input sizes within feasible time complexity.