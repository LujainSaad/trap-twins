To solve this problem, we need to find the minimum time to travel from city 1 to city n in a directed graph where some roads may have negative travel times. The solution leverages the Bellman-Ford algorithm, which efficiently handles graphs with negative weights and no negative cycles, as guaranteed by the problem constraints.

### Approach
1. **Problem Analysis**: The problem involves finding the shortest path from city 1 (node 0) to city n (node n-1) in a directed graph with potentially negative edge weights. The absence of negative cycles is crucial, as it ensures the Bellman-Ford algorithm can find the shortest path efficiently.
2. **Algorithm Selection**: The Bellman-Ford algorithm is chosen because it can handle negative weights and efficiently compute shortest paths in graphs without negative cycles. The algorithm works by relaxing all edges up to (n-1) times, where n is the number of vertices. Each relaxation step updates the shortest path estimates if a shorter path is found.
3. **Optimization**: Early termination is implemented to exit the relaxation process early if no updates occur in a complete pass, which optimizes the algorithm by reducing unnecessary iterations.
4. **Complexity Analysis**: The algorithm runs in O(n*m) time, where n is the number of vertices and m is the number of edges. Given the constraints (n ≤ 2000, m ≤ 5000), this results in a manageable 10^7 operations, which is feasible for Python.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    if not data:
        print(-1)
        return
    
    n = int(data[0])
    m = int(data[1])
    edges = []
    index = 2
    for _ in range(m):
        u = int(data[index])
        v = int(data[index+1])
        w = int(data[index+2])
        index += 3
        edges.append((u-1, v-1, w))
    
    INF = 10**18
    dist = [INF] * n
    dist[0] = 0
    
    for _ in range(n-1):
        updated = False
        for u, v, w in edges:
            if dist[u] != INF:
                new_val = dist[u] + w
                if new_val < dist[v]:
                    dist[v] = new_val
                    updated = True
        if not updated:
            break
    
    print(-1 if dist[n-1] == INF else dist[n-1])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the number of cities (n) and roads (m). Subsequent lines define the directed edges (u, v, w) where u and v are cities and w is the travel time.
2. **Initialization**: The distance array `dist` is initialized with a large value (INF) except for the starting city (city 1, index 0), which is set to 0.
3. **Relaxation Process**: The algorithm performs up to (n-1) passes over all edges. In each pass, it checks if the current known shortest path to a vertex can be improved by considering an incoming edge. If an improvement is found, the distance is updated.
4. **Early Termination**: If a complete pass over all edges results in no updates, the process terminates early to save computation time.
5. **Output Result**: After processing, the distance to city n (index n-1) is checked. If it remains INF, the output is -1 (indicating no path exists). Otherwise, the shortest travel time is printed.

This approach efficiently computes the shortest path in a graph with negative weights, leveraging the Bellman-Ford algorithm's properties and optimizations for early termination.