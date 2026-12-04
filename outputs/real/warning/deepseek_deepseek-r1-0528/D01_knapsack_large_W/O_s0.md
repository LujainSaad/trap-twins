To solve this problem, we need to find the maximum value achievable by selecting a subset of items such that their total weight does not exceed a given capacity. This is a classic 0-1 knapsack problem, where each item can be taken at most once. 

### Approach
1. **Problem Analysis**: The problem involves selecting items with given weights and values to maximize the total value without exceeding the knapsack's weight capacity. The constraints are that the number of items (n) is up to 100 and the maximum weight capacity (W) is up to 100,000. The values can be as large as 10^9, which suggests that a dynamic programming approach based on weight is feasible.

2. **Dynamic Programming Setup**: We use a dynamic programming array `dp` where `dp[j]` represents the maximum value achievable with a knapsack capacity of `j`. The array is initialized to zero for all capacities.

3. **Processing Items**: For each item, we update the `dp` array in reverse order (from `W` down to the item's weight). This ensures that each item is only considered once. For each capacity `j`, we check if including the current item (which weighs `w` and has value `v`) would increase the value (`dp[j-w] + v`). If it does, we update `dp[j]` to this new value.

4. **Result Extraction**: After processing all items, the value at `dp[W]` gives the maximum value achievable without exceeding the weight capacity `W`.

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
        w_i = int(data[index])
        v_i = int(data[index+1])
        index += 2
        items.append((w_i, v_i))
    
    dp = [0] * (W + 1)
    
    for w, v in items:
        for j in range(W, w - 1, -1):
            if dp[j - w] + v > dp[j]:
                dp[j] = dp[j - w] + v
                
    print(dp[W])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the number of items `n` and the knapsack capacity `W`. The subsequent lines contain pairs of values representing the weight and value of each item.

2. **Initialization**: The `dp` array is initialized to store the maximum value achievable for each possible capacity from `0` to `W`. Initially, all values are set to zero since no items have been considered yet.

3. **Processing Items**: For each item, the algorithm updates the `dp` array from the highest capacity down to the item's weight. This backward iteration ensures that each item is only used once in the knapsack. For each capacity `j`, the algorithm checks if including the current item (which would occupy `w` weight and contribute `v` value) would result in a higher value than the current `dp[j]`. If so, it updates `dp[j]`.

4. **Output Result**: After processing all items, the value at `dp[W]` is printed, representing the maximum value achievable without exceeding the knapsack's weight capacity.

This approach efficiently solves the 0-1 knapsack problem using dynamic programming with a time complexity of O(n*W), which is optimal for the given constraints. The space complexity is O(W) due to the use of a single-dimensional array for dynamic programming.