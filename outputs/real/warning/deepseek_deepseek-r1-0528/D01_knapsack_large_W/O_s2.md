To solve this problem, we need to find the maximum value achievable by selecting a subset of items such that their total weight does not exceed a given capacity. This is a classic 0/1 knapsack problem, where each item can be taken at most once. 

### Approach
1. **Problem Analysis**: The problem involves selecting items with given weights and values to maximize the total value without exceeding the weight capacity. The constraints are:
   - Number of items, \( n \), is up to 100.
   - Maximum weight capacity, \( W \), is up to \( 10^5 \).
   - Each item's weight \( w_i \) is between 1 and \( W \), and its value \( v_i \) is up to \( 10^9 \).

2. **Dynamic Programming Setup**: We use a dynamic programming array `dp` where `dp[j]` represents the maximum value achievable with a total weight of exactly `j`. The array is initialized to zero for all weights, indicating no items have been selected initially.

3. **DP Array Update**: For each item, we update the `dp` array in reverse order (from `W` down to the item's weight). This ensures each item is only considered once. For each weight `j`, we check if including the current item (which weighs \( w_i \) and has value \( v_i \)) improves the value at `dp[j]` compared to not including it.

4. **Result Extraction**: After processing all items, the maximum value in the `dp` array (from index 0 to \( W \)) is the answer, as it represents the highest value achievable without exceeding the weight capacity.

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
        v_i = int(data[index + 1])
        index += 2
        items.append((w_i, v_i))
    
    dp = [0] * (W + 1)
    
    for w_i, v_i in items:
        for j in range(W, w_i - 1, -1):
            candidate = dp[j - w_i] + v_i
            if candidate > dp[j]:
                dp[j] = candidate
                
    print(max(dp))

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of items) and \( W \) (weight capacity). Subsequent lines provide each item's weight and value.
2. **Initialization**: The `dp` array is initialized to store the maximum value achievable for each possible weight (from 0 to \( W \)). Initially, all values are zero since no items have been processed.
3. **Processing Items**: For each item, the algorithm updates the `dp` array in reverse order (from \( W \) down to the item's weight). This ensures that each item is only considered once. The value at each weight `j` is updated if including the current item (resulting in a weight of `j` and value of `dp[j - w_i] + v_i`) is better than the current value.
4. **Result Calculation**: After processing all items, the maximum value in the `dp` array is printed. This value represents the optimal solution to the knapsack problem given the constraints.

This approach efficiently solves the problem using dynamic programming, leveraging the constraints to optimize both time and space complexity. The algorithm runs in \( O(n \times W) \) time, which is feasible given the problem constraints.