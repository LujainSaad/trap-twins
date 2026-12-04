To solve this problem, we need to find the maximum total population of villages where we can build guard towers such that no two adjacent villages (connected by a road) both have a tower. The villages form a connected graph with exactly one cycle (unicyclic graph). 

### Approach
1. **Problem Analysis**: The problem reduces to finding the maximum independent set in a unicyclic graph (a connected graph with exactly one cycle). The solution involves:
   - **Tree Processing**: For trees attached to the cycle, we use dynamic programming (DP) to compute two values for each node:
     - `dp0[node]`: Maximum population sum when the node is not included.
     - `dp1[node]`: Maximum population sum when the node is included.
   - **Cycle Processing**: The cycle is broken into a linear chain by removing an edge. We then solve two cases:
     - **Case 1**: The first node of the cycle is not included. We compute the maximum sum for the remaining chain.
     - **Case 2**: The first node is included, so the last node cannot be included (due to the cycle constraint). We compute the maximum sum under this constraint.
   - **Result**: The maximum value obtained from the two cases is the solution.

2. **Algorithm Selection**:
   - **Leaf Removal**: Identify the cycle nodes by iteratively removing leaves (nodes with degree 1).
   - **Dynamic Programming for Trees**: Process trees attached to cycle nodes in a bottom-up manner (from leaves to the cycle nodes).
   - **Cycle Traversal**: Traverse the cycle to form a linear chain.
   - **DP for Cycle**: Solve the chain DP for two scenarios (first node included or not) and combine the results.

3. **Complexity Analysis**:
   - **Time Complexity**: O(N) where N is the number of villages. Each step (leaf removal, tree processing, cycle traversal) processes each node and edge once.
   - **Space Complexity**: O(N) for storing graph, DP arrays, and other auxiliary data structures.

### Solution Code
```python
import sys
from collections import deque

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    weights = list(map(int, data[1:1+n]))
    edges = []
    graph = [[] for _ in range(n+1)]
    index = 1 + n
    for i in range(n):
        u = int(data[index])
        v = int(data[index+1])
        index += 2
        graph[u].append(v)
        graph[v].append(u)
        edges.append((u, v))
    
    deg = [0] * (n+1)
    for i in range(1, n+1):
        deg[i] = len(graph[i])
    
    deg_temp = deg[:]
    q_cycle = deque()
    for i in range(1, n+1):
        if deg_temp[i] == 1:
            q_cycle.append(i)
            
    while q_cycle:
        u = q_cycle.popleft()
        for v in graph[u]:
            if deg_temp[v] > 1:
                deg_temp[v] -= 1
                if deg_temp[v] == 1:
                    q_cycle.append(v)
                    
    cycle_nodes = set(i for i in range(1, n+1) if deg_temp[i] >= 2)
    
    dp0 = [0] * (n+1)
    dp1 = [0] * (n+1)
    for i in range(1, n+1):
        dp1[i] = weights[i-1]
        
    deg_work = deg[:]
    q = deque()
    for i in range(1, n+1):
        if deg_work[i] == 1 and i not in cycle_nodes:
            q.append(i)
            
    while q:
        u = q.popleft()
        for v in graph[u]:
            if deg_work[v] > 0:
                dp0[v] += max(dp0[u], dp1[u])
                dp1[v] += dp0[u]
                deg_work[v] -= 1
                if deg_work[v] == 1 and v not in cycle_nodes:
                    q.append(v)
        deg_work[u] = 0
        
    if not cycle_nodes:
        ans = 0
        for i in range(1, n+1):
            ans = max(ans, dp0[i], dp1[i])
        print(ans)
        return
        
    start =