To solve this problem, we need to find the minimum battery usage required for a delivery drone to travel from station 1 to station n through a directed graph with weighted edges. The solution involves efficiently computing the shortest path from the starting station (1) to the destination station (n) using Dijkstra's algorithm, which is suitable given the non-negative edge weights.

### Approach
1. **Graph Representation**: The stations and flight links are represented as a directed graph using an adjacency list. Each node (station) points to a list of tuples representing connected stations and the battery usage for each link.
2. **Initialization**: Initialize a distance array `dist` where each entry is set to a large value (infinity) except for the starting station (1), which is set to 0.
3. **Priority Queue**: Use a min-heap (priority queue) to process nodes in order of increasing distance from the start. The heap starts with the initial station (1) and a distance of 0.
4. **Processing Nodes**: For each node popped from the heap:
   - Skip if the popped distance is greater than the current known distance (indicating outdated information).
   - If the popped node is the destination (n), break out of the loop early as the minimal distance is found.
   - Otherwise, for each neighbor of the current node, calculate the new distance via the current node. If this new distance is better than the known distance, update the distance and push the neighbor into the heap.
5. **Result Extraction**: After processing, if the distance to station n remains infinity, output -1 (indicating no path exists). Otherwise, output the computed minimal distance.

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
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the number of stations (n) and flight links (m).
2. **Graph Construction**: The graph is built as an adjacency list where each station entry contains tuples of connected stations and the corresponding battery usage.
3. **Distance Initialization**: The distance array `dist` is initialized with infinity (`10^18`), except for the starting station (1) which is set to 0.
4. **Heap Processing**: The min-heap processes nodes starting from station 1. For each node, it checks neighbors, updates their distances if a shorter path is found, and pushes updated distances into the heap.
5. **Early Termination**: The loop terminates early if the destination station (n) is popped from the heap, ensuring efficiency.
6. **Output Result**: After processing, the distance to station n is checked. If it remains infinity, -1 is printed; otherwise, the minimal distance is printed.

This approach efficiently computes the shortest path in a directed graph with non-negative weights using Dijkstra's algorithm, optimized with a min-heap for priority processing. The solution handles all edge cases, including unreachable destinations, by leveraging early termination and distance checks.