To solve this problem, we need to find the minimum time to travel from city 1 to city n in a directed graph where some roads may have negative weights. The solution leverages the Bellman-Ford algorithm, which efficiently handles graphs with negative weights as long as there are no negative cycles, which is guaranteed in this problem.

### Approach
1. **Problem Analysis**: The problem involves finding the shortest path from city 1 (node 0) to city n (node n-1) in a directed graph with potentially negative edge weights. The absence of negative cycles ensures that the Bellman-Ford algorithm can compute the shortest paths correctly within n-1 iterations.
2. **Algorithm Selection**: The Bellman-Ford algorithm is chosen because it efficiently handles graphs with negative weights. The algorithm works by relaxing all edges repeatedly (up to n-1 times), updating the shortest path estimates until no further improvements can be made.
3. **Optimization**: The algorithm includes an early termination check. If during an iteration no updates are made to any node's distance, the algorithm breaks early, as further iterations would not yield any improvements.
4. **Complexity Analysis**: The algorithm runs in O(n*m) time, where n is the number of cities and m is the number of roads. Given the constraints (n ≤ 2000, m ≤ 5000), this approach is feasible.

### Solution Code
```python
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
    
    print(dist[n-1] if dist[n-1] != INF else -1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read from standard input, parsing the number of cities (n) and roads (m), followed by the details of each road (source city, destination city, and travel time).
2. **Initialization**: The distance array `dist` is initialized with a large value (10^18) to represent infinity, except for the starting city (city 1, index 0) which is set to 0.
3. **Bellman-Ford Execution**: The algorithm performs up to n-1 iterations. In each iteration, it relaxes all edges: for each edge (u, v, w), if the distance to u plus the weight w is less than the current distance to v, the distance to v is updated. The loop breaks early if no updates occur in an entire iteration.
4. **Output Result**: After processing, if the distance to city n (index n-1) remains infinity, it prints -1, indicating the city is unreachable. Otherwise, it prints the shortest travel time.

This approach efficiently computes the shortest path in a graph with negative weights, leveraging early termination for optimization, and handles large input sizes within feasible time complexity.