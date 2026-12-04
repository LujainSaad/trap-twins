To solve this problem, we need to find the minimum travel time from city 1 to city n in a directed graph with non-negative edge weights. The solution involves using Dijkstra's algorithm, which efficiently computes the shortest path in such graphs.

### Approach
1. **Problem Analysis**: The problem involves navigating a directed graph where each road (edge) has a non-negative travel time (weight). The goal is to find the shortest path from city 1 to city n.
2. **Intuition**: Dijkstra's algorithm is suitable here because it efficiently finds the shortest path in graphs with non-negative weights by iteratively selecting the node with the smallest known distance and relaxing its neighbors.
3. **Algorithm Selection**: We use Dijkstra's algorithm with a priority queue (min-heap) to process nodes in order of increasing distance from the start node (city 1). This ensures that once a node is processed, its shortest distance is determined.
4. **Complexity Analysis**: The algorithm processes each node and edge once. With a priority queue, each insertion and extraction operation is O(log V), leading to an overall time complexity of O((V + E) log V), where V is the number of nodes (cities) and E is the number of edges (roads). Given the constraints (n ≤ 2000, m ≤ 5000), this is efficient.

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
2. **Graph Construction**: An adjacency list `graph` is built where each entry `graph[u]` contains tuples `(v, w)` representing a road from city `u` to city `v` with travel time `w`.
3. **Initialization**: The distance array `dist` is initialized to a large value (INF), except for the starting city (city 1) which is set to 0. A priority queue (min-heap) is initialized with the starting node.
4. **Dijkstra's Algorithm**: The algorithm processes nodes in order of increasing distance. For each node, it checks all outgoing edges, updating the shortest known distance to neighboring nodes if a shorter path is found. Updated distances are pushed into the priority queue.
5. **Output Result**: After processing all nodes, the distance to city `n` is printed. If it remains INF, meaning no path exists, `-1` is printed.

This approach efficiently computes the shortest path in the given directed graph with non-negative weights, leveraging Dijkstra's algorithm for optimal performance.