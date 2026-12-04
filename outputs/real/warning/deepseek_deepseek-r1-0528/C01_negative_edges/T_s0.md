To solve this problem, we need to find the minimum time required to travel from city 1 to city n in a directed graph where some roads may have negative travel times. The solution leverages the Bellman-Ford algorithm, which efficiently handles graphs with negative weights and ensures the shortest path is found when no negative cycles exist, as guaranteed by the problem constraints.

### Approach
1. **Problem Analysis**: The problem involves finding the shortest path in a directed graph with potentially negative edge weights. Given the constraints (n ≤ 2000, m ≤ 5000) and the absence of negative cycles, the Bellman-Ford algorithm is suitable. This algorithm works by relaxing all edges iteratively up to (n-1) times, where each iteration potentially improves the shortest path estimates.
2. **Algorithm Selection**: The Bellman-Ford algorithm is chosen because it efficiently handles graphs with negative weights and no negative cycles. The algorithm relaxes each edge (n-1) times, ensuring the shortest paths are found. Early termination is implemented if no updates occur in an entire iteration, optimizing performance.
3. **Complexity Analysis**: The algorithm runs in O(n*m) time, where n is the number of cities and m is the number of roads. Given the constraints (n ≤ 2000, m ≤ 5000), the worst-case time is 10^6 operations, which is feasible for Python.
4. **Implementation Details**: 
   - Initialize distances from city 1 to all other cities as infinity, except city 1 which is set to 0.
   - Perform (n-1) iterations of relaxing all edges. If during an iteration no updates occur, terminate early.
   - After processing, if the distance to city n remains infinity, output -1 (indicating no path exists). Otherwise, output the computed distance.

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
    for _ in range(m):
        u = int(data[index])
        v = int(data[index+1])
        w = int(data[index+2])
        edges.append((u, v, w))
        index += 3
        
    INF = 10**18
    dist = [INF] * (n+1)
    dist[1] = 0
    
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
            
    print(dist[n] if dist[n] != INF else -1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the number of cities (n) and roads (m). Subsequent values represent the roads (u, v, w), indicating a directed road from city u to city v taking w minutes.
2. **Initialization**: The distance array `dist` is initialized with infinity (`10^18`), except for the starting city (city 1) which is set to 0.
3. **Bellman-Ford Algorithm**: The algorithm performs (n-1) iterations where each road is relaxed. If relaxing a road (u, v, w) results in a shorter path to v, the distance to v is updated. Early termination occurs if no updates happen in an entire iteration.
4. **Output Result**: After processing, if the distance to city n remains infinity, it means city n is unreachable, and -1 is printed. Otherwise, the shortest distance to city n is printed.

This approach efficiently computes the shortest path in a graph with negative weights and no negative cycles, leveraging early termination to optimize performance.