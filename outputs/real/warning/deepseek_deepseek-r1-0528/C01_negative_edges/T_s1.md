To solve this problem, we need to find the minimum time to travel from city 1 to city n in a directed graph where some roads may have negative travel times. The key challenge is handling negative weights while ensuring that no negative cycles exist, as guaranteed by the problem statement. 

### Approach
1. **Problem Analysis**: The problem involves finding the shortest path in a directed graph with potentially negative edge weights. Given the constraints (n ≤ 2000 and m ≤ 5000), an efficient algorithm like Bellman-Ford is suitable because it handles negative weights and ensures correctness in the absence of negative cycles.
2. **Bellman-Ford Algorithm**: This algorithm works by relaxing all edges up to (n-1) times, where n is the number of vertices. Each relaxation step updates the shortest path estimates. The absence of negative cycles ensures the algorithm converges within (n-1) iterations.
3. **Early Termination**: To optimize, we terminate the relaxation process early if no updates occur in a complete iteration, indicating that the shortest paths have been found.
4. **Handling Unreachable Cities**: If the destination city (city n) remains unreachable (i.e., its distance remains at the initial large value), we return -1.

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
        edges.append((u-1, v-1, w))
    
    INF = 10**18
    dist = [INF] * n
    dist[0] = 0
    
    for i in range(n-1):
        updated = False
        for u, v, w in edges:
            if dist[u] != INF:
                new_val = dist[u] + w
                if new_val < dist[v]:
                    dist[v] = new_val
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
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the number of cities (n) and roads (m). Subsequent lines define the roads as tuples (source, destination, weight).
2. **Initialization**: The distance array `dist` is initialized with a large value (`INF`), except for the starting city (city 1, index 0) which is set to 0.
3. **Bellman-Ford Execution**: The algorithm performs up to (n-1) iterations. In each iteration, it checks all edges. If a shorter path is found via an edge, the destination's distance is updated. The loop breaks early if no updates occur in an entire iteration.
4. **Output Result**: After processing, if the distance to the destination city (city n, index n-1) remains `INF`, it means the city is unreachable, and -1 is printed. Otherwise, the shortest distance is printed.

This approach efficiently handles the constraints and leverages the Bellman-Ford algorithm's properties to compute the shortest path in graphs with negative weights, ensuring correctness and optimal performance.