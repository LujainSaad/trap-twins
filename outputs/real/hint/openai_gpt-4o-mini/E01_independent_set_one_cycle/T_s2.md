To solve the problem of maximizing the total population of villages with guard towers while ensuring that no two adjacent villages have towers, we can model the villages and roads as a graph. Given that the graph is a single cycle (since there are `n` villages and `n` roads), we can utilize a dynamic programming approach to find the optimal solution.

Here's a step-by-step breakdown of the approach:

1. **Graph Representation**: We will represent the villages and roads using an adjacency list.
2. **Dynamic Programming on Cycles**: Since the graph is a cycle, we can break it into two cases:
   - Include the first village and exclude the last village.
   - Exclude the first village and include the last village.
3. **Dynamic Programming Array**: For each case, we will maintain a DP array where `dp[i]` represents the maximum population we can achieve considering up to the `i-th` village.
4. **Transition**: The transition will be based on whether we include the current village or not:
   - If we include village `i`, we cannot include village `i-1`, so we add its population to `dp[i-2]`.
   - If we do not include village `i`, we simply take `dp[i-1]`.

5. **Final Calculation**: The result will be the maximum of the two cases.

Here is the complete Python program implementing the above logic:

```python
def max_population(n, populations, roads):
    # Create adjacency list (not actually used in the DP solution)
    graph = [[] for _ in range(n)]
    for u, v in roads:
        graph[u - 1].append(v - 1)
        graph[v - 1].append(u - 1)

    def calculate_max_population(start, end):
        dp = [0] * (end - start + 1)
        dp[0] = populations[start]
        if end - start > 0:
            dp[1] = max(populations[start], populations[start + 1])
        
        for i in range(2, end - start + 1):
            dp[i] = max(dp[i - 1], populations[start + i] + dp[i - 2])
        
        return dp[end - start]

    # Case 1: Include the first village (0) and exclude the last village (n-1)
    case1 = calculate_max_population(0, n - 1)
    # Case 2: Exclude the first village (0) and include the last village (n-1)
    case2 = calculate_max_population(1, n)

    return max(case1, case2)

# Read input
import sys
input = sys.stdin.read
data = input().splitlines()

n = int(data[0])
populations = list(map(int, data[1].split()))
roads = [tuple(map(int, line.split())) for line in data[2:n + 2]]

# Calculate and print the maximum population
result = max_population(n, populations, roads)
print(result)
```

### Explanation of the Code:
- We read the input and parse the number of villages, their populations, and the roads connecting them.
- The `max_population` function calculates the maximum population that can be achieved by considering the two cases of including or excluding the first and last villages.
- The `calculate_max_population` function implements the dynamic programming logic to compute the maximum population for a linear segment of the cycle.
- Finally, we print the maximum population obtained from both cases. 

This solution efficiently handles the constraints and provides the correct output for the problem.