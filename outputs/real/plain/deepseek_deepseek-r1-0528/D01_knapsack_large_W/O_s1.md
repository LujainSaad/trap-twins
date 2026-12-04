To solve this problem, we need to find the maximum value achievable by selecting a subset of items such that their total weight does not exceed a given capacity. This is a classic 0-1 knapsack problem, where each item can be taken at most once. 

### Approach
1. **Problem Analysis**: The problem involves selecting items with given weights and values to maximize the total value without exceeding a weight capacity. The constraints are that the number of items (n) is up to 100 and the capacity (W) is up to 100,000. The values can be as large as 10^9, so we need an efficient solution.
2. **Dynamic Programming (DP) Setup**: We use a DP array `dp` of size `W+1` where `dp[j]` represents the maximum value achievable with a weight capacity of `j`. Initialize all elements to 0 since no items have been processed yet.
3. **Processing Items**: For each item, update the DP array in reverse order (from `W` down to the item's weight). This ensures that each item is only considered once. For each weight `j`, update `dp[j]` to be the maximum of its current value or the value obtained by including the current item (i.e., `dp[j - weight] + value`).
4. **Result Extraction**: After processing all items, the value at `dp[W]` gives the maximum value achievable within the weight capacity, since the DP array is non-decreasing (higher capacities can at least hold the same value as lower capacities).

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    W = int(data[1])
    items = []
    index = 2
    for i in range(n):
        w = int(data[index])
        v = int(data[index+1])
        index += 2
        items.append((w, v))
    
    dp = [0] * (W + 1)
    
    for w, v in items:
        for j in range(W, w - 1, -1):
            if dp[j] < dp[j - w] + v:
                dp[j] = dp[j - w] + v
                
    print(dp[W])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are `n` (number of items) and `W` (capacity). The subsequent lines contain pairs of weights and values for each item.
2. **Initialization**: The DP array `dp` is initialized to store the maximum value achievable for each possible weight capacity from 0 to `W`. Initially, all values are set to 0.
3. **Processing Items**: For each item, the algorithm updates the DP array from the highest capacity (`W`) down to the item's weight. This backward update ensures that each item is only considered once. For each capacity `j`, the algorithm checks if including the current item (which would add its weight and value) results in a higher value than the current `dp[j]`.
4. **Output Result**: After processing all items, the value at `dp[W]` is printed, representing the maximum value achievable without exceeding the weight capacity `W`.

This approach efficiently solves the 0-1 knapsack problem using dynamic programming with a space-optimized solution, leveraging reverse iteration to ensure each item is processed only once. The time complexity is O(n*W), which is feasible given the constraints.