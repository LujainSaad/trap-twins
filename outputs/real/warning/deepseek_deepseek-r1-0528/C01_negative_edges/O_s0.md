
To solve this problem, we need to find the minimum travel time from city 1 to city n in a directed graph with non-negative edge weights. The solution involves using Dijkstra's algorithm, which efficiently computes the shortest path in such graphs.

### Approach
1. **Problem Analysis**: The problem involves navigating a directed graph where each road has a non-negative travel time. The goal is to find the shortest path from city 1 to city n. If no path exists, we should return -1.
2. **Intuition**: Dijkstra's algorithm is suitable here because it efficiently finds the shortest path in graphs with non-negative weights by always expanding the least costly path first.
3. **Algorithm Selection**: We use a priority queue (min-heap) to keep track of the next node to visit, prioritized by the current shortest known distance. This ensures that once we reach city n, we have the shortest possible path.
4. **Optimization**: The algorithm breaks early upon processing city n, as further processing won't yield a shorter path to n due to the non-negative weights.
5. **Complexity Analysis**: The algorithm runs in O(m log m) time, where m is the number of roads. This is efficient given the constraints (n ≤ 2000, m ≤ 5000).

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
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(heap, (nd, v))
    
    print(dist[n] if dist[n] != INF else -1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the number of cities (n) and roads (m).
2. **Graph Construction**: An adjacency list `graph` is built where each entry contains tuples of connected cities and the corresponding road weight.
3. **Initialization**: The distance array `dist` is initialized to a large value (INF) except for the starting city (city 1), which is set to 0. The priority queue starts with city 1 and distance 0.
4. **Dijkstra's Algorithm**: The algorithm processes nodes in order of increasing distance. For each node, it checks all outgoing roads, updating the shortest known distance to neighboring cities if a shorter path is found.
5. **Termination Condition**: The loop terminates early if the destination city (n) is popped from the queue, ensuring efficiency.
6. **Output**: After processing, the distance to city n is printed. If it remains INF, -1 is printed indicating no path exists.

This approach efficiently computes the shortest path using Dijkstra's algorithm, leveraging a priority queue for optimal performance.