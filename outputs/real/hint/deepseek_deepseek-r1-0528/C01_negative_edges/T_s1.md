To solve this problem, we need to find the minimum travel time from city 1 to city n in a directed graph where some roads may have negative travel times. The solution must handle negative weights efficiently while ensuring that no negative cycles exist in the graph, as guaranteed by the problem statement.

### Approach
1. **Problem Analysis**: The problem involves finding the shortest path in a directed graph with potentially negative edge weights. Given the constraints (n ≤ 2000, m ≤ 5000), Dijkstra's algorithm is unsuitable due to negative weights. Instead, the Bellman-Ford algorithm is appropriate because it can handle negative weights and efficiently compute shortest paths in such graphs, especially since there are no negative cycles.
2. **Bellman-Ford Algorithm**: The algorithm works by relaxing all edges repeatedly. For each iteration, it updates the shortest path estimates for all nodes. Since the shortest path in a graph without negative cycles can have at most (n-1) edges, the algorithm runs for (n-1) iterations. Early termination occurs if no updates are made in an entire iteration, optimizing performance.
3. **Initialization**: The distance from city 1 to itself is initialized to 0, and all other distances are set to a large value (infinity) initially.
4. **Relaxation**: For each edge (u, v, w), if the current distance to u plus the weight w is less than the current distance to v, update the distance to v. This process is repeated up to (n-1) times.
5. **Result Extraction**: After processing, if the distance to city n remains infinity, it means city n is unreachable, and we return -1. Otherwise, the computed distance is the answer.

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
    dist = [INF] * (n+1)
    dist[1] = 0
    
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
            
    print(dist[n] if dist[n] != INF else -1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the number of cities (n) and roads (m). Subsequent lines define the roads as tuples (u, v, w), indicating a directed road from city u to city v with travel time w.
2. **Initialization**: The distance array `dist` is initialized with a large value (INF) to represent initially unreachable cities. The starting city (city 1) is set to 0.
3. **Bellman-Ford Execution**: The algorithm runs for up to (n-1) iterations. In each iteration, all edges are processed to relax the distance estimates. If an edge leads to a shorter path to a node, the distance is updated. The loop terminates early if no updates occur in a full iteration.
4. **Output Result**: After processing, the distance to city n is checked. If it remains INF, city n is unreachable, and -1 is printed. Otherwise, the computed shortest travel time is printed.

This approach efficiently handles the constraints and leverages the Bellman-Ford algorithm's ability to manage negative weights while ensuring optimal performance through early termination.