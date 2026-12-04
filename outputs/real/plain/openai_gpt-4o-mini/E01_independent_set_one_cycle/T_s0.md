To solve the problem of maximizing the total population of villages with guard towers while ensuring that no two adjacent villages can both have a tower, we can model the villages and roads as a graph. The problem can be approached using a graph traversal technique, specifically Depth-First Search (DFS), to explore the villages and their connections.

Here's a complete Python program that implements this solution:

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
    
    for i in range(2, n + 2):
        u, v = map(int, data[i].split())
        graph[u - 1].append(v - 1)
        graph[v - 1].append(u - 1)
    
    # To store the maximum population we can get
    dp = [[0, 0] for _ in range(n)]  # dp[i][0] = max population without tower at i, dp[i][1] = with tower at i
    
    def dfs(node, parent):
        dp[node][1] = populations[node]  # If we place a tower here
        for neighbor in graph[node]:
            if neighbor == parent:
                continue
            dfs(neighbor, node)
            dp[node][0] += max(dp[neighbor][0], dp[neighbor][1])  # If no tower at this node
            dp[node][1] += dp[neighbor][0]  # If tower at this node, can't place at neighbor
    
    # Start DFS from node 0 (village 1)
    dfs(0, -1)
    
    # The answer is the maximum of placing a tower at the root or not
    result = max(dp[0][0], dp[0][1])
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Reading**: The program reads the number of villages and their populations, followed by the roads connecting the villages.

2. **Graph Representation**: An adjacency list is created using a `defaultdict` to represent the graph of villages.

3. **Dynamic Programming Array**: A 2D list `dp` is initialized where `dp[i][0]` represents the maximum population that can be achieved without placing a tower in village `i`, and `dp[i][1]` represents the maximum population with a tower in village `i`.

4. **Depth-First Search (DFS)**: The `dfs` function is defined to traverse the graph recursively. For each village:
   - If a tower is placed in the current village, the population of that village is added to `dp[node][1]`, and we can only add the populations from neighbors where no tower is placed.
   - If no tower is placed in the current village, we take the maximum of either placing or not placing a tower in each of its neighbors.

5. **Final Calculation**: After the DFS completes, the maximum population is determined by taking the maximum of placing or not placing a tower at the root village (village 1).

6. **Output**: Finally, the result is printed.

### Complexity:
- **Time Complexity**: O(n), since each village and road is processed once.
- **Space Complexity**: O(n) for the adjacency list and the DP table. 

This solution efficiently handles the constraints provided in the problem statement.