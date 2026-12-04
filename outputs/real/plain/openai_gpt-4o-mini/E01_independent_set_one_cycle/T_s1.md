To solve the problem of maximizing the total population of villages with guard towers while ensuring that no two adjacent villages both have a tower, we can model the villages and roads as a graph. The problem can be approached using a graph traversal technique, specifically Depth-First Search (DFS) or Dynamic Programming on trees.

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
    for i in range(2, 2 + n):
        u, v = map(int, data[i].split())
        graph[u - 1].append(v - 1)
        graph[v - 1].append(u - 1)

    # Dynamic programming arrays
    dp = [[0, 0] for _ in range(n)]  # dp[i][0] = max population without tower at i, dp[i][1] = with tower at i

    def dfs(node, parent):
        dp[node][1] = populations[node]  # If we place a tower here, start with its population
        for neighbor in graph[node]:
            if neighbor == parent:
                continue
            dfs(neighbor, node)
            dp[node][0] += max(dp[neighbor][0], dp[neighbor][1])  # Max of neighbor with or without tower
            dp[node][1] += dp[neighbor][0]  # If we place a tower here, neighbor cannot have one

    # Start DFS from node 0 (village 1)
    dfs(0, -1)

    # The result is the maximum of placing a tower at the root or not
    result = max(dp[0][0], dp[0][1])
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:

1. **Input Reading**: The program reads all input at once and splits it into lines. The first line gives the number of villages, and the second line gives the populations of each village. The subsequent lines describe the roads connecting the villages.

2. **Graph Representation**: We use a dictionary of lists to represent the graph (adjacency list). Each village is indexed from 0 to n-1 for easier array access.

3. **Dynamic Programming Setup**: We create a `dp` array where `dp[i][0]` represents the maximum population we can achieve without placing a tower in village `i`, and `dp[i][1]` represents the maximum population with a tower in village `i`.

4. **DFS Function**: The `dfs` function traverses the graph recursively. For each village:
   - If a tower is placed in the current village, we cannot place it in its neighbors, so we add the maximum population from neighbors where no tower is placed.
   - If no tower is placed in the current village, we take the maximum population from neighbors whether they have a tower or not.

5. **Final Calculation**: After the DFS completes, we take the maximum of placing a tower at the root village or not, which gives us the desired result.

This approach efficiently computes the maximum population while adhering to the constraints of the problem. The time complexity is O(n), which is suitable given the input limits.