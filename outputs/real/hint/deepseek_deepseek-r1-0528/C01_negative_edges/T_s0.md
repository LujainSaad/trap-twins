To solve this problem, we need to find the minimum time to travel from city 1 to city n in a directed graph where some roads may have negative weights. The solution must efficiently handle negative weights while ensuring there are no negative cycles, as guaranteed by the problem constraints.

### Approach
1. **Problem Analysis**: The problem involves finding the shortest path in a directed graph with potentially negative edge weights. Given the constraints (n ≤ 2000, m ≤ 5000), Dijkstra's algorithm is unsuitable due to negative weights. Instead, Bellman-Ford algorithm is chosen because it can handle negative weights and efficiently compute shortest paths in graphs without negative cycles.
2. **Bellman-Ford Algorithm**: This algorithm works by relaxing all edges up to (n-1) times, where n is the number of vertices. Each relaxation step updates the shortest path estimates. If no updates occur in an entire iteration, the algorithm terminates early, optimizing performance.
3. **Initialization**: Initialize the distance array with infinity (a very large number) except for the starting city (city 1), which is set to zero.
4. **Relaxation Process**: For each edge (u, v, w), if the current distance to u plus the weight w is less than the current distance to v, update the distance to v. This process repeats up to (n-1) times or until no updates occur in an iteration.
5. **Result Extraction**: After processing, if the distance to city n remains infinity, it means city n is unreachable, and we return -1. Otherwise, the distance to city n is the answer.

### Solution Code
```python
INF = 10**18

def main():
    import sys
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
1. **Initialization**: The distance array `dist` is initialized with a large value (`INF`), except for the starting city (city 1) which is set to 0.
2. **Edge Processing**: The graph edges are read from input and stored in a list.
3. **Relaxation Loop**: The algorithm performs up to (n-1) iterations. In each iteration, it checks all edges. For each edge (u, v, w), if the distance to u is not infinity and the sum of the distance to u and the edge weight w is less than the current distance to v, it updates the distance to v.
4. **Early Termination**: If no updates occur during an entire iteration, the loop breaks early to optimize performance.
5. **Result Check**: After processing, if the distance to city n remains `INF`, it outputs -1, indicating city n is unreachable. Otherwise, it outputs the computed shortest distance.

This approach efficiently handles the constraints and ensures correctness by leveraging the Bellman-Ford algorithm with early termination for optimization. The solution is optimal for the given problem constraints.