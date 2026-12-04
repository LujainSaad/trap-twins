The problem matches the well-known **Single-Source Shortest Path (SSSP)** problem with **negative edge weights** (specifically solved by the Bellman-Ford algorithm). 

### Key Differences from the Standard Bellman-Ford Problem:
1. **Destination-Specific Output**: 
   - The standard Bellman-Ford computes shortest paths to all nodes from the source.
   - This version only requires the shortest path to a single destination (city `n`).

2. **Early Termination Optimization**:
   - The algorithm terminates early if no distance updates occur in an entire relaxation pass, leveraging the problem's guarantee of no negative cycles.

3. **Handling Unreachability**:
   - Outputs `-1` if the destination city `n` is unreachable (distance remains infinity).

4. **Input Guarantees**:
   - Explicit assurance of no negative cycles (unlike generic Bellman-Ford which must detect them).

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
    
    for _ in range(n - 1):
        updated = False
        for u, v, w in edges:
            u_idx = u - 1
            v_idx = v - 1
            if dist[u_idx] != INF:
                new_val = dist[u_idx] + w
                if new_val < dist[v_idx]:
                    dist[v_idx] = new_val
                    updated = True
        if not updated:
            break
            
    print(dist[n-1] if dist[n-1] != INF else -1)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Input Parsing**: Reads the number of cities `n` and roads `m`, followed by `m` road definitions (start city `u`, end city `v`, time `w`).
2. **Initialization**: Sets up a distance array `dist` where:
   - `dist[0] = 0` (distance from city 1 to itself).
   - All other distances initialized to infinity (`10^18`).
3. **Bellman-Ford Execution**:
   - Relaxes all edges up to `n-1` times.
   - Early termination if no distance updates occur in a full pass.
4. **Output**: Prints the distance to city `n` (index `n-1`) if reachable; otherwise `-1`.

This approach efficiently handles negative weights and leverages early termination for optimization, adhering to the problem constraints.