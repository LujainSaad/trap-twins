To solve this problem, we need to find the maximum total value of items that can be placed in a knapsack without exceeding its weight capacity. Each item can be taken at most once. Given the constraints where the number of items is small (up to 100) but the knapsack capacity can be very large (up to \(10^9\)), a traditional dynamic programming approach based on weight is infeasible. Instead, we use a dynamic programming approach based on the total value of the items.

### Approach
1. **Problem Analysis**: The problem is a classic 0-1 Knapsack problem. The challenge lies in the large knapsack capacity, which makes a weight-based DP approach impractical. However, since the total value of items is bounded (each item's value is at most 1000 and there are at most 100 items), the maximum possible total value is 100,000. This allows us to use a value-based DP approach.
2. **Dynamic Programming Setup**: We define a DP array where `dp[j]` represents the minimum weight required to achieve a total value of `j`. Initialize `dp[0]` to 0 (since zero value requires zero weight) and all other entries to a large number (indicating initially unreachable values).
3. **Processing Items**: For each item, update the DP array in reverse order (from the current maximum achievable value down to the item's value). This ensures each item is only considered once. For each value `j`, update `dp[j]` to be the minimum of its current value or `dp[j - v_i] + w_i` (the weight required to achieve value `j` by including the current item).
4. **Finding the Result**: After processing all items, the solution is the largest value `j` for which `dp[j]` is less than or equal to the knapsack capacity `W`. This is found by iterating from the maximum possible value down to zero.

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
    
    max_val = 100000
    dp = [10**18] * (max_val + 1)
    dp[0] = 0
    total_val = 0
    
    for w_i, v_i in items:
        total_val += v_i
        end = min(total_val, max_val)
        for j in range(end, v_i - 1, -1):
            if dp[j - v_i] + w_i < dp[j]:
                dp[j] = dp[j - v_i] + w_i
    
    ans = 0
    end_val = min(total_val, max_val)
    for j in range(end_val, -1, -1):
        if dp[j] <= W:
            ans = j
            break
    print(ans)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the number of items `n` and the knapsack capacity `W`. The subsequent lines contain pairs of values representing each item's weight and value.
2. **Initialization**: The `dp` array is initialized to a large number (10^18) to represent initially unreachable values, except for `dp[0]` which is set to 0 (zero value requires zero weight).
3. **Processing Items**: For each item, the algorithm updates the `dp` array in reverse order. This ensures that each item is only considered once per value. The update checks if including the current item allows achieving a higher value with a lower weight.
4. **Finding the Result**: After processing all items, the solution is found by scanning the `dp` array from the highest possible value down to zero. The first value `j` for which `dp[j]` is within the knapsack capacity `W` is the answer, as it represents the highest achievable value without exceeding the weight limit.

This approach efficiently leverages the bounded total value of items to solve the knapsack problem even when the knapsack capacity is very large. The complexity is \(O(n \times \text{max_val})\), which is feasible given the constraints.