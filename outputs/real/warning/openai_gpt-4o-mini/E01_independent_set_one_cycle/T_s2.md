To solve the problem of maximizing the total population of villages with guard towers while ensuring that no two adjacent villages both have a tower, we can model the villages and roads as a graph. The problem can be approached using a graph traversal technique, specifically Depth-First Search (DFS) or Breadth-First Search (BFS), to explore the villages and apply a dynamic programming strategy on trees.

### Problem Breakdown:
1. **Graph Representation**: We will represent the villages and roads using an adjacency list.
2. **Dynamic Programming on Trees**: We will use a dynamic programming approach where we maintain two states for each village:
   - `dp[village][0]`: Maximum population if the village does not have a tower.
   - `dp[village][1]`: Maximum population if the village has a tower.
3. **DFS Traversal**: We will perform a DFS traversal to fill in our DP table based on the states of the neighboring villages.

### Steps:
1. Read the input values and construct the graph.
2. Initialize a DP table to store the maximum populations for each village.
3. Perform a DFS from an arbitrary starting village (since the graph is connected) to compute the DP values.
4. The result will be the maximum of the two states for the starting village.

Here is the complete Python program that implements this approach:

```python
def main():
    import sys
    from collections import defaultdict

    input = sys.stdin.read
    data = input().splitlines()

    n = int(data[0])
    populations = list(map(int, data[1].split()))
    
    # Create adjacency list for the graph
    graph = defaultdict(list)
    for i in range(2, n + 2):
        u, v = map(int, data[i].split())
        graph[u - 1].append(v - 1)
        graph[v - 1].append(u - 1)

    # DP arrays
    dp = [[0, 0] for _ in range(n)]
    visited = [False] * n

    def dfs(v):
        visited[v] = True
        dp[v][1] = populations[v]  # If we place a tower here
        dp[v][0] = 0  # If we do not place a tower here

        for neighbor in graph[v]:
            if not visited[neighbor]:
                dfs(neighbor)
                dp[v][0] += max(dp[neighbor][0], dp[neighbor][1])  # Max of neighbor with or without tower
                dp[v][1] += dp[neighbor][0]  # If we place a tower here, neighbor cannot have one

    # Start DFS from the first village (0-indexed)
    dfs(0)

    # The answer is the maximum of placing a tower or not at the root
    result = max(dp[0][0], dp[0][1])
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- We read the input and construct the graph using an adjacency list.
- We define a `dfs` function that computes the DP values for each village recursively.
- The DP values are filled based on whether we place a tower in the current village or not, considering the states of its neighbors.
- Finally, we print the maximum population that can be achieved by either placing a tower at the starting village or not.

### Complexity:
- **Time Complexity**: O(n), since we visit each village and each road exactly once.
- **Space Complexity**: O(n), for storing the graph and the DP states. 

This solution efficiently handles the constraints provided in the problem statement.