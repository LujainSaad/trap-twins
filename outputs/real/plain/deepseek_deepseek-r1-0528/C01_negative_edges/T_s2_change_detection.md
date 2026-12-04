Yes, this problem matches the well-known **Single-Source Shortest Path (SSSP) problem with negative edge weights**, specifically solved by the **Bellman-Ford algorithm**.

### Differences in this version compared to the standard Bellman-Ford problem:
1. **Output Requirement**:  
   The standard Bellman-Ford algorithm computes shortest paths from a single source to all other nodes. Here, we only need the shortest path from city 1 (source) to city n (specific destination).

2. **Negative Cycle Handling**:  
   The standard Bellman-Ford includes an additional step to detect negative cycles by performing an extra iteration. This version explicitly states there are no negative cycles, so that detection step is omitted.

3. **Early Termination Optimization**:  
   The standard algorithm runs for exactly \(n-1\) iterations. This version includes an optimization to terminate early if no distance updates occur in an iteration, which is safe due to the absence of negative cycles.

4. **Output Handling**:  
   If the destination city (n) is unreachable, the problem requires outputting `-1` instead of leaving the distance as infinity (which is typical in standard implementations).

5. **Input Constraints**:  
   The problem allows very large edge weights (up to \(10^9\) in magnitude) and a moderate number of nodes (2000) and edges (5000), which influences the choice of a sufficiently large infinity value (\(10^{18}\)) to prevent overflow.

The solution efficiently computes the shortest path using Bellman-Ford with early termination, leveraging the problem's guarantees to simplify the algorithm.