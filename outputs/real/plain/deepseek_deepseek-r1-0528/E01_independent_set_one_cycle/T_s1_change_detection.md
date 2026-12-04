To solve this problem, we need to find the maximum total population of villages where no two adjacent villages both have a guard tower. The villages are connected in a unicyclic graph (a single cycle with trees attached). The solution involves breaking the cycle into a tree and then solving the problem on the tree with constraints to ensure the solution respects the original graph's adjacency constraints.

### Approach
1. **Cycle Detection**: The graph is unicyclic (exactly one cycle). We perform a depth-first search (DFS) to detect a back edge, which indicates a cycle. Removing this edge converts the graph into a tree.
2. **Tree Construction**: Using the parent pointers from the DFS, we construct a tree where each node knows its children.
3. **Dynamic Programming (DP) on Tree**: We use a post-order traversal to compute two values for each node:
   - `dp0[node]`: Maximum population sum when the node is not selected.
   - `dp1[node]`: Maximum population sum when the node is selected (cannot select any of its children).
4. **Handling the Cycle Constraint**: The original cycle constraint is handled by forbidding one endpoint of the removed edge from being selected. We run the DP twice:
   - Once forbidding the first endpoint of the removed edge.
   - Once forbidding the second endpoint.
5. **Result Calculation**: The solution is the maximum value obtained from the two DP runs.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    
    n = int(data[0])
    w = list(map(int, data[1:1+n]))
    
    graph = [[] for _ in range(n)]
    index = 1 + n
    for i in range(n):
        u = int(data[index]) - 1
        v = int(data[index+1]) - 1
        index += 2
        graph[u].append(v)
        graph[v].append(u)
    
    visited = [False] * n
    parent_arr = [-1] * n
    stack = [0]
    visited[0] = True
    back_edge = None
    found = False
    while stack and not found:
        u = stack.pop()
        for v in graph[u]:
            if v == parent_arr[u]:
                continue
            if visited[v]:
                back_edge = (u, v)
                found = True
                break
            else:
                visited[v] = True
                parent_arr[v] = u
                stack.append(v)
    
    if back_edge is None:
        u = 0
        for v in graph[0]:
            if v != 0:
                back_edge = (0, v)
                break
    
    u, v = back_edge
    
    children = [[] for _ in range(n)]
    for i in range(n):
        if parent_arr[i] != -1:
            children[parent_arr[i]].append(i)
    
    stack = [0]
    order = []
    while stack:
        node = stack.pop()
        order.append(node)
        for child in children[node]:
            stack.append(child)
    order.reverse()
    
    NEG_INF = -10**18
    
    def run_dp(constraint_set):
        dp0 = [0] * n
        dp1 = [0] * n
        for node in order:
            dp0[node] = 0
            dp1[node] = w[node]
            for child in children[node]:
                dp0[node] += max(dp0[child], dp1[child])
                dp1[node] += dp0[child]
            if node in constraint_set:
                dp1[node] = NEG_INF
        return max(dp0[0], dp1[0])
    
    ans1 = run_dp({u})
    ans2 = run_dp({v})
    print(max(ans1, ans2))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Input Parsing**: The input is read and parsed into the number of villages `n`, their populations `w`, and the graph edges.
2. **Cycle Detection**: Using DFS, we traverse the graph to find a back edge, which indicates a cycle. The first back edge encountered is stored as `back_edge`.
3. **Tree Construction**: The graph is converted into a tree by removing the back edge. The parent-child relationships are established using the parent array from DFS.
4. **Post-order Traversal**: We perform a post-order traversal (children before parents) to process nodes from leaves to root.
5. **Dynamic Programming**: For each node, we compute:
   - `dp0[node]`: Sum of populations when the node is not selected, considering the best (max) of its children's selected or not selected states.
   - `dp1[node]`: Sum of populations when the node is selected, adding the populations of its children's not selected states.
   - If the node is in the constraint set (one endpoint of the removed edge), `dp1[node]` is set to a very low value (`NEG_INF`) to enforce the constraint.
6. **Result Calculation**: The DP is run twice, each time forbidding one endpoint of the removed edge. The maximum value from these two runs is the solution, printed as the result.

This approach efficiently handles the unicyclic graph by breaking it into a tree and solving the problem with dynamic programming while respecting the original adjacency constraints. The complexity is linear, O(n), making it suitable for large inputs.