This problem is a classic **Single-Source Shortest Path (SSSP)** problem with negative edge weights, specifically matching the **Bellman-Ford algorithm** problem. The Bellman-Ford algorithm is designed to handle graphs with negative weights where no negative cycles exist, which aligns perfectly with the problem constraints.

### Key Differences from the Classic Bellman-Ford Problem:
1. **Target-Specific Output**:  
   The classic Bellman-Ford computes shortest paths from a source to all nodes. Here, we only need the shortest path from city 1 to city \( n \), not all cities. This allows for potential early termination if the path to city \( n \) stabilizes before other paths.

2. **No Negative Cycle Check**:  
   The problem explicitly guarantees no cycles with negative total time. Thus, unlike the classic Bellman-Ford (which includes a cycle detection step), this solution omits cycle checks, simplifying the implementation.

3. **Early Termination Optimization**:  
   The algorithm terminates early if no updates occur in an entire relaxation iteration. This leverages the problem's structure to improve efficiency without compromising correctness.

4. **Handling Unreachability**:  
   If city \( n \) remains unreachable (distance remains infinity), the solution outputs \(-1\), which is a standard approach for unreachable targets in pathfinding problems.

### Solution Code:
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
            
    print(dist[n-1] if dist[n-1] != INF else -1)

if __name__ == "__main__":
    main()
```

### Explanation:
1. **Input Handling**:  
   The input is read in one go for efficiency. The first two values are \( n \) (cities) and \( m \) (roads). Subsequent lines define roads as tuples \((u, v, w)\).

2. **Initialization**:  
   Distance array `dist` is initialized with infinity (`INF`), except for the starting city (city 1, index 0), set to 0.

3. **Relaxation Process**:  
   For up to \( n-1 \) iterations, all edges are relaxed. If relaxing an edge \((u, v, w)\) yields a shorter path to \( v \), the distance is updated. The loop breaks early if no updates occur in an iteration.

4. **Output**:  
   After processing, if the distance to city \( n \) (index \( n-1 \)) remains `INF`, it outputs \(-1\) (unreachable). Otherwise, it prints the shortest path distance.

This approach efficiently computes the shortest path in \( O(n \cdot m) \) time, leveraging Bellman-Ford's ability to handle negative weights while optimizing for early termination and target-specific output.