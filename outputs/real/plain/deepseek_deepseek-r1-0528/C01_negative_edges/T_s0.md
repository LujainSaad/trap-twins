To solve this problem, we need to find the minimum travel time from city 1 to city n in a directed graph where some roads may have negative travel times. The solution must efficiently handle negative weights while ensuring no negative cycles exist, as guaranteed by the problem constraints.

### Approach
1. **Problem Analysis**: The problem involves finding the shortest path in a directed graph with potentially negative edge weights. Given the constraints (n ≤ 2000, m ≤ 5000), an algorithm like Dijkstra's is unsuitable due to negative weights. Instead, Bellman-Ford algorithm is chosen because it efficiently handles graphs with negative weights and no negative cycles.
2. **Bellman-Ford Algorithm**: This algorithm works by relaxing all edges up to (n-1) times, where n is the number of vertices. Each relaxation step updates the shortest path estimates. If no updates occur in an entire iteration, the algorithm terminates early, optimizing performance.
3. **Initialization**: Initialize the distance to all cities as infinity (a sufficiently large number) except the starting city (city 1), which is set to zero.
4. **Relaxation Process**: For each iteration, relax all edges. If relaxing an edge results in a shorter path to the destination city, update the distance. The process repeats up to (n-1) times or until no more updates occur.
5. **Result Extraction**: After processing, if the distance to city n remains infinity, it means city n is unreachable from city 1, and we output -1. Otherwise, the computed distance is the answer.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        print(-1)
        return
    
    n = int(data[0])
    m = int(data[1])
    edges = []
    index = 2
    for i in range(m):
        u = int(data[index])
        v = int(data[index+1])
        w = int(data[index+2])
        index += 3
        edges.append((u, v, w))
    
    INF = 10**18
    dist = [INF] * n
    dist[0] = 0
    
    for i in range(n-1):
        updated = False
        for (u, v, w) in edges:
            u_idx = u - 1
            v_idx = v - 1
            if dist[u_idx] != INF:
                new_val = dist[u_idx] + w
                if new_val < dist[v_idx]:
                    dist[v_idx] = new_val
                    updated = True
        if not updated:
            break
            
    if dist[n-1] == INF:
        print(-1)
    else:
        print(dist[n-1])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the number of cities (n) and roads (m). Subsequent lines define the roads (edges) as tuples (source, destination, weight).
2. **Initialization**: The distance array `dist` is initialized with infinity (`INF`), except for the starting city (city 1 at index 0), which is set to 0.
3. **Relaxation Loop**: The algorithm runs up to (n-1) times. In each iteration, it checks all edges. If a shorter path is found via an edge, the destination's distance is updated. The loop breaks early if no updates occur in an entire iteration.
4. **Output Result**: After processing, if the distance to city n (index n-1) remains `INF`, it outputs -1 (unreachable). Otherwise, it prints the shortest path distance.

This approach efficiently computes the shortest path in graphs with negative weights and no negative cycles, leveraging the Bellman-Ford algorithm with early termination for optimization. The solution handles the constraints effectively and ensures correctness as per the problem requirements.