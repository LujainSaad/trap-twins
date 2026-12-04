To solve the problem of maximizing the total population of villages with guard towers while ensuring that no two adjacent villages both have a tower, we can model the villages and roads as a graph. Given that the graph is a single cycle (since there are `n` villages and `n` roads), we can utilize a dynamic programming approach to solve this problem efficiently.

Here's a step-by-step breakdown of the solution:

1. **Input Parsing**: Read the number of villages, their populations, and the roads connecting them.
2. **Graph Representation**: Represent the villages and roads as an adjacency list.
3. **Dynamic Programming on Cycles**: Since the graph is a cycle, we can break it into two cases:
   - Include the first village and exclude the last.
   - Exclude the first village and include the last.
4. **Dynamic Programming Logic**: For each case, use a dynamic programming array to keep track of the maximum population that can be achieved up to each village, considering the constraints of not placing towers in adjacent villages.
5. **Result Calculation**: The result will be the maximum of the two cases computed.

Here’s the complete Python program implementing the above logic:

```python
def max_population_in_towers(n, populations, roads):
    from collections import defaultdict
    
    # Create an adjacency list for the graph
    graph = defaultdict(list)
    for u, v in roads:
        graph[u - 1].append(v - 1)
        graph[v - 1].append(u - 1)
    
    # Function to calculate max population for a linear arrangement of villages
    def dp_linear(start, end):
        dp = [0] * (end - start + 1)
        dp[0] = populations[start]
        if end > start:
            dp[1] = max(populations[start], populations[start + 1])
        
        for i in range(2, end - start + 1):
            dp[i] = max(dp[i - 1], populations[start + i] + dp[i - 2])
        
        return dp[end - start]
    
    # Case 1: Include the first village (0) and exclude the last village (n-1)
    case1 = dp_linear(0, n - 2)
    
    # Case 2: Exclude the first village (0) and include the last village (n-1)
    case2 = dp_linear(1, n - 1)
    
    # The result is the maximum of both cases
    return max(case1, case2)

# Main function to read input and output the result
def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    n = int(data[0])
    populations = list(map(int, data[1].split()))
    roads = [tuple(map(int, line.split())) for line in data[2:n+2]]
    
    result = max_population_in_towers(n, populations, roads)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- **Graph Construction**: We use a `defaultdict` to create an adjacency list for the villages.
- **Dynamic Programming Function**: The `dp_linear` function calculates the maximum population for a linear segment of the graph, which is used for both cases of the cycle.
- **Main Function**: It reads input, processes it, and prints the result.

### Complexity:
- The time complexity of the solution is O(n), which is efficient given the constraints (up to 200,000 villages). The space complexity is also O(n) due to the storage of the graph and the dynamic programming array.