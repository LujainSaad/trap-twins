To solve the problem of maximizing the total population of villages with guard towers while ensuring that no two adjacent villages both have a tower, we can model the villages and roads as a graph. The problem can be approached using a graph traversal technique, specifically Depth-First Search (DFS) or Dynamic Programming on Trees.

Here's a step-by-step breakdown of the approach:

1. **Graph Representation**: We will represent the villages and roads using an adjacency list. Each village will be a node, and each road will be an edge connecting two nodes.

2. **Dynamic Programming on Trees**: We will use a dynamic programming approach where we maintain two states for each village:
   - `dp[village][0]`: The maximum population we can achieve if we do not place a tower in this village.
   - `dp[village][1]`: The maximum population we can achieve if we do place a tower in this village.

3. **DFS Traversal**: We will perform a DFS to calculate the values of `dp[village][0]` and `dp[village][1]` for each village. The transitions will be:
   - If we do not place a tower in the current village, we can take the maximum of either placing or not placing a tower in each of its neighbors.
   - If we do place a tower in the current village, we can only take the values from its neighbors where we do not place a tower.

4. **Result Calculation**: After processing all villages, the result will be the maximum of placing or not placing a tower in the root village.

Here is the complete Python program implementing the above logic:

```python
def main():
    import sys
    from collections import defaultdict
    
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    populations = list(map(int, data[1].split()))
    
    # Create an adjacency list for the graph
    graph = defaultdict(list)
    for i in range(2, 2 + n):
        u, v = map(int, data[i].split())
        graph[u - 1].append(v - 1)
        graph[v - 1].append(u - 1)
    
    # DP arrays
    dp = [[0, 0] for _ in range(n)]
    visited = [False] * n
    
    def dfs(v):
        visited[v] = True
        dp[v][1] = populations[v]  # If we place a tower here
        for neighbor in graph[v]:
            if not visited[neighbor]:
                dfs(neighbor)
                dp[v][0] += max(dp[neighbor][0], dp[neighbor][1])  # Not placing a tower here
                dp[v][1] += dp[neighbor][0]  # Placing a tower here, can't place in neighbor
    
    # Start DFS from the first village (0-indexed)
    dfs(0)
    
    # The result is the maximum of placing or not placing a tower in the root village
    result = max(dp[0][0], dp[0][1])
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read the input and construct the graph using an adjacency list.
- We define a `dfs` function that computes the `dp` values for each village.
- The `dp` array is filled based on the rules defined above during the DFS traversal.
- Finally, we print the maximum population that can be achieved by either placing or not placing a tower in the root village.

This solution efficiently handles the constraints and computes the result in linear time relative to the number of villages and roads, making it suitable for the input limits provided.