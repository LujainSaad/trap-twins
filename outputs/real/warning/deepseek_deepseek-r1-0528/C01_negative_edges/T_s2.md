To solve this problem, we need to find the minimum travel time from city 1 to city n in a directed graph where some roads may have negative weights. The solution must efficiently handle negative weights while ensuring correctness given the constraint that there are no negative cycles in the graph.

### Approach
1. **Problem Analysis**: The problem involves finding the shortest path in a directed graph with potentially negative edge weights. Given the absence of negative cycles, we can use the Bellman-Ford algorithm, which is suitable for such scenarios. The Bellman-Ford algorithm works by relaxing all edges repeatedly, updating the shortest path estimates until no more updates are needed or after \(n-1\) iterations (where \(n\) is the number of nodes).

2. **Intuition**: The Bellman-Ford algorithm iteratively relaxes each edge, adjusting the shortest path estimates. Each iteration can potentially propagate the shortest path through one more edge. After \(n-1\) iterations, the shortest paths to all nodes are guaranteed to be found if no negative cycles exist. Early termination is possible if no updates occur in an entire iteration, indicating convergence.

3. **Algorithm Selection**: The Bellman-Ford algorithm is chosen for its ability to handle negative weights and its simplicity. The algorithm involves:
   - Initializing the distance to the source city (city 1) as 0 and all other cities as infinity.
   - Relaxing all edges \(n-1\) times, where each relaxation updates the shortest path if a shorter path is found.
   - Early termination if no updates occur in an iteration, optimizing performance.

4. **Complexity Analysis**: The algorithm runs in \(O(n \times m)\) time, where \(n\) is the number of cities and \(m\) is the number of roads. Given the constraints \(n \leq 2000\) and \(m \leq 5000\), the worst-case time complexity is \(2000 \times 5000 = 10,000,000\) operations, which is feasible for Python.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    if not data:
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
    dist = [INF] * (n+1)
    dist[1] = 0
    
    for i in range(n-1):
        updated = False
        for (u, v, w) in edges:
            if dist[u] != INF:
                new_val = dist[u] + w
                if new_val < dist[v]:
                    dist[v] = new_val
                    updated = True
        if not updated:
            break
            
    if dist[n] == INF:
        print(-1)
    else:
        print(dist[n])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the number of cities \(n\) and roads \(m\). Subsequent lines represent the directed roads with their respective weights.
2. **Initialization**: The distance array `dist` is initialized with a large value (infinity), except for the source city (city 1), which is set to 0.
3. **Bellman-Ford Execution**: The algorithm performs up to \(n-1\) iterations. In each iteration, it checks all roads. If a shorter path to a city is found via a neighboring city, the distance is updated. The loop breaks early if no updates occur in an iteration, indicating convergence.
4. **Output Result**: After processing, if the distance to city \(n\) remains infinity, it outputs -1 (indicating no path). Otherwise, it outputs the shortest path distance.

This approach efficiently handles the constraints and leverages the Bellman-Ford algorithm's properties to manage negative weights while ensuring correctness through iterative relaxation and early termination.