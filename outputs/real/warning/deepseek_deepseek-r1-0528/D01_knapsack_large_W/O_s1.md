To solve this problem, we need to find the maximum value achievable by selecting a subset of items such that their total weight does not exceed a given capacity. This is a classic 0-1 knapsack problem, where each item can be taken at most once. 

### Approach
1. **Problem Analysis**: The problem involves selecting items with given weights and values to maximize the total value without exceeding the weight capacity. The constraints are:
   - Number of items, `n`, is up to 100.
   - Maximum weight capacity, `W`, is up to 100,000.
   - Each item has a weight `wi` (1 ≤ `wi` ≤ `W`) and a value `vi` (1 ≤ `vi` ≤ 10^9).

2. **Dynamic Programming (DP) Setup**: We use a DP array `dp` of size `W+1` where `dp[j]` represents the maximum value achievable with a weight capacity of `j`. Initialize `dp` with zeros, indicating no items are selected initially.

3. **DP Array Update**: For each item, update the DP array in reverse order (from `W` down to the item's weight). This ensures each item is only considered once. For each weight `j` from `W` down to `wi`, update `dp[j]` to be the maximum of its current value or the value obtained by including the current item (`dp[j - wi] + vi`).

4. **Result Extraction**: After processing all items, the value `dp[W]` gives the maximum value achievable without exceeding the weight capacity `W`.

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
    
    for w_i, v_i in items:
        for j in range(W, w_i - 1, -1):
            if dp[j] < dp[j - w_i] + v_i:
                dp[j] = dp[j - w_i] + v_i
                
    print(dp[W])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are `n` (number of items) and `W` (weight capacity). Subsequent lines provide the weight `wi` and value `vi` for each item.
2. **Initialization**: The DP array `dp` is initialized to store the maximum value achievable for each possible weight capacity from 0 to `W`. Initially, all values are zero because no items have been selected.
3. **Processing Items**: For each item, the DP array is updated in reverse order (from `W` down to the item's weight). This ensures that each item is only considered once. For each weight `j`, if including the current item (with weight `wi` and value `vi`) results in a higher value than the current `dp[j]`, it is updated.
4. **Output Result**: After processing all items, `dp[W]` contains the maximum value achievable without exceeding the weight capacity `W`, which is printed as the result.

This approach efficiently solves the 0-1 knapsack problem using dynamic programming with a time complexity of O(n*W) and a space complexity of O(W), which is optimal for the given constraints.