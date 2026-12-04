To solve this problem, we need to find the minimum travel time from city 1 to city n in a directed graph with non-negative edge weights. The solution involves using Dijkstra's algorithm, which efficiently computes the shortest path in such graphs.

### Approach
1. **Graph Representation**: The cities and roads are represented as a directed graph using an adjacency list. Each city is a node, and each road is a directed edge from node `u` to node `v` with weight `w`.
2. **Initialization**: We initialize an array `dist` to store the minimum travel time from city 1 (node 0) to all other cities. Initially, all values are set to a large number (infinity), except for the starting city (city 1), which is set to 0.
3. **Priority Queue**: We use a min-heap (priority queue) to keep track of the next node to process. The heap stores tuples of the form `(distance, node)`, allowing us to always process the node with the smallest current distance first.
4. **Processing Nodes**: For each node popped from the heap, we check if its recorded distance is still valid. If it is, we explore all its outgoing edges. For each neighbor, we calculate the new distance via the current node. If this new distance is better than the previously recorded distance, we update the distance and push the neighbor into the heap.
5. **Early Termination**: If we pop the target city (city n, node `n-1`) from the heap, we immediately terminate the loop since Dijkstra's algorithm guarantees that the shortest path to this node has been found.
6. **Result Extraction**: After processing, if the distance to city n remains infinity, it means the city is unreachable, and we output -1. Otherwise, we output the recorded distance.

### Solution Code
```python
import heapq

def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    m = int(data[1])
    graph = [[] for _ in range(n)]
    index = 2
    for _ in range(m):
        u = int(data[index])
        v = int(data[index+1])
        w = int(data[index+2])
        index += 3
        u -= 1
        v -= 1
        graph[u].append((v, w))
    
    INF = 10**18
    dist = [INF] * n
    dist[0] = 0
    heap = [(0, 0)]
    
    while heap:
        d, u = heapq.heappop(heap)
        if d != dist[u]:
            continue
        if u == n-1:
            break
        for v, w in graph[u]:
            new_d = d + w
            if new_d < dist[v]:
                dist[v] = new_d
                heapq.heappush(heap, (new_d, v))
                
    print(dist[n-1] if dist[n-1] != INF else -1)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are `n` (number of cities) and `m` (number of roads).
2. **Graph Construction**: The graph is built as an adjacency list where each entry contains tuples of neighboring nodes and the corresponding road weight.
3. **Dijkstra's Algorithm**: The algorithm starts from city 1 (node 0) and processes nodes in order of increasing distance. For each node, it checks all outgoing edges, updating the shortest path to neighboring nodes if a shorter path is found.
4. **Heap Usage**: The min-heap ensures that the node with the smallest current distance is processed next, optimizing the path discovery process.
5. **Termination Condition**: The loop terminates early if the target city (node `n-1`) is reached, as further processing is unnecessary once the shortest path is found.
6. **Output Result**: After processing, the distance to city n is checked. If it remains infinity, the output is -1 (unreachable); otherwise, the shortest distance is printed.

This approach efficiently handles the constraints and ensures optimal performance using Dijkstra's algorithm with a min-heap for priority queue operations.