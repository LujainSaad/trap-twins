To solve this problem, we need to find the minimum time required to travel from city 1 to city n in a directed graph where some roads may have negative travel times. The solution leverages the Bellman-Ford algorithm, which efficiently handles graphs with negative weights as long as there are no negative cycles, which is guaranteed in this problem.

### Approach
1. **Problem Analysis**: The problem involves finding the shortest path from city 1 to city n in a directed graph with potentially negative edge weights. The absence of negative cycles ensures that the shortest path can be found using the Bellman-Ford algorithm.
2. **Bellman-Ford Algorithm**: This algorithm works by relaxing all edges up to \(n-1\) times (where \(n\) is the number of cities). Each relaxation step updates the shortest path estimates if a shorter path is found. The algorithm can terminate early if no updates occur in an entire iteration, optimizing performance.
3. **Initialization**: Initialize the distance to city 1 as 0 and all other cities as infinity (a sufficiently large number, \(10^{18}\)).
4. **Relaxation Process**: For each iteration from 1 to \(n-1\), relax all edges. If during any iteration, no updates are made to any distance, the algorithm exits early.
5. **Result Extraction**: After processing, if the distance to city n remains infinity, it means city n is unreachable, and we return -1. Otherwise, the distance to city n is the answer.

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
        edges.append((u, v, w))
    
    INF = 10**18
    dist = [INF] * n
    dist[0] = 0
    
    for _ in range(n-1):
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
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the number of cities \(n\) and roads \(m\). The subsequent values represent the roads (edges) with their start city, end city, and travel time.
2. **Initialization**: The distance array `dist` is initialized with infinity (\(10^{18}\)) except for the starting city (city 1 at index 0), which is set to 0.
3. **Bellman-Ford Execution**: The algorithm runs for up to \(n-1\) iterations. In each iteration, all edges are processed. For each edge \((u, v, w)\), if the current distance to \(u\) plus \(w\) is less than the current distance to \(v\), the distance to \(v\) is updated. The loop exits early if no updates occur in an entire iteration.
4. **Output Result**: After processing, if the distance to city \(n\) (index \(n-1\)) remains infinity, it outputs -1, indicating city \(n\) is unreachable. Otherwise, it prints the shortest travel time.

This approach efficiently handles the constraints and leverages the Bellman-Ford algorithm's ability to manage negative weights while ensuring optimal performance with early termination.