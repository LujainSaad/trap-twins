
To solve this problem, we need to find the maximum value achievable by selecting a subset of items such that their total weight does not exceed a given capacity. This is a classic 0-1 knapsack problem, where each item can be taken at most once. 

### Approach
1. **Problem Analysis**: The problem involves selecting items with given weights and values to maximize the total value without exceeding the weight capacity. The constraints are that the number of items (n) is up to 100 and the capacity (W) is up to 100,000. The values can be as large as 1,000,000,000, making a value-based dynamic programming approach infeasible due to high memory requirements.

2. **Dynamic Programming Setup**: We use a dynamic programming array `dp` where `dp[j]` represents the maximum value achievable with a total weight of exactly `j`. The array is initialized to zero, indicating that initially, no items are selected, and the value is zero for all weights.

3. **Iterative Update**: For each item, we update the `dp` array in reverse order (from `W` down to the item's weight). This ensures that each item is only considered once. For each weight `j`, we check if including the current item (which weighs `w` and has value `v`) improves the value at `j` by comparing `dp[j]` with `dp[j - w] + v`.

4. **Result Extraction**: After processing all items, the maximum value in the `dp` array is the answer, as it represents the highest value achievable without exceeding the weight capacity.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    W = int(data[1])
    dp = [0] * (W + 1)
    
    index = 2
    for _ in range(n):
        w = int(data[index])
        v = int(data[index + 1])
        index += 2
        for j in range(W, w - 1, -1):
            candidate = dp[j - w] + v
            if candidate > dp[j]:
                dp[j] = candidate
    
    print(max(dp))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are `n` (number of items) and `W` (weight capacity).
2. **Initialization**: The `dp` array is initialized to store the maximum value achievable for each possible weight up to `W`. Initially, all values are zero because no items have been selected.
3. **Processing Items**: For each item, the algorithm updates the `dp` array from `W` down to the item's weight. This reverse iteration ensures that each item is only considered once in the knapsack.
4. **Updating Values**: For each weight `j`, the algorithm checks if including the current item (which adds weight `w` and value `v`) results in a higher value than the current `dp[j]`. If so, `dp[j]` is updated.
5. **Result Calculation**: After processing all items, the maximum value in the `dp` array is printed, representing the solution to the problem.

This approach efficiently solves the 0-1 knapsack problem using dynamic programming with a time complexity of O(n*W) and a space complexity of O(W), which is feasible given the problem constraints.