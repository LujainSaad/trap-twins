To solve this problem, we need to find the minimum travel time from city 1 to city n in a directed graph with non-negative edge weights. The solution involves using Dijkstra's algorithm, which efficiently computes the shortest path in such graphs.

### Approach
1. **Graph Representation**: The cities and roads are represented as a directed graph using an adjacency list. Each entry in the adjacency list for a city `u` contains tuples `(v, w)`, where `v` is the destination city and `w` is the travel time from `u` to `v`.
2. **Initialization**: Initialize an array `dist` where `dist[i]` represents the minimum travel time from city 1 to city `i`. Set `dist[1]` to 0 (since the travel time from city 1 to itself is zero) and all other entries to a large value (infinity).
3. **Priority Queue**: Use a min-heap (priority queue) to process cities in order of increasing travel time. The heap starts with the initial city (city 1) and its travel time (0).
4. **Processing Nodes**: While the heap is not empty, extract the city `u` with the smallest current travel time. If `u` is the destination city `n`, break out of the loop early since we have found the shortest path. Otherwise, for each neighbor `v` of `u`, calculate the new travel time `new_d` as `dist[u] + w`. If `new_d` is less than the current `dist[v]`, update `dist[v]` and push `(new_d, v)` into the heap.
5. **Result Extraction**: After processing, if `dist[n]` remains at its initial large value, output -1 indicating that city `n` is unreachable. Otherwise, output `dist[n]`.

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
        if u == n:
            break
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
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the number of cities `n` and roads `m`.
2. **Graph Construction**: The graph is built as an adjacency list where each road from city `u` to `v` with weight `w` is stored as `(v, w)` in the list for `u`.
3. **Dijkstra's Algorithm**: The algorithm starts from city 1 with a travel time of 0. The priority queue processes each city in order of increasing travel time. For each city `u` popped from the queue, its neighbors' travel times are updated if a shorter path is found.
4. **Early Termination**: If the destination city `n` is popped from the queue, the loop terminates early since the shortest path has been found.
5. **Output Result**: After processing, if the travel time to city `n` remains at the initial large value (`INF`), it means city `n` is unreachable, and -1 is printed. Otherwise, the shortest travel time is printed.

This approach efficiently computes the shortest path in a directed graph with non-negative edge weights using Dijkstra's algorithm, leveraging a priority queue for optimal performance.