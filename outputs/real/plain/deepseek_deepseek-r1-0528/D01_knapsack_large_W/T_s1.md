To solve this problem, we need to find the maximum value achievable by selecting a subset of items such that the total weight of the selected items does not exceed a given capacity. This is a classic 0/1 knapsack problem. Given the constraints where the number of items is small (up to 100) but the capacity can be very large (up to \(10^9\)), a dynamic programming approach based on values rather than weights is more efficient.

### Approach
1. **Problem Analysis**: The problem involves selecting items with given weights and values to maximize the total value without exceeding the weight capacity. The challenge lies in handling large capacities efficiently.
2. **Key Insight**: Instead of tracking the maximum value for each possible weight (which is infeasible for large capacities), we track the minimum weight required to achieve each possible value. The maximum value we can achieve is bounded by the sum of all item values (up to \(100 \times 1000 = 100,000\)).
3. **Dynamic Programming Setup**: 
   - Initialize a DP array where `dp[j]` represents the minimum weight needed to achieve a total value `j`. The size of this array is the sum of all item values plus one.
   - Initialize `dp[0]` to 0 (no items selected) and all other entries to a large number (indicating initially unreachable values).
4. **Processing Items**: For each item, update the DP array in reverse order (from the highest value down to the item's value) to avoid reprocessing the same item multiple times. For each value `j`, update `dp[j]` if including the current item results in a lower weight for achieving value `j`.
5. **Result Extraction**: After processing all items, the solution is the highest value `j` for which `dp[j]` is less than or equal to the given capacity \(W\).

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    if not data:
        return
    
    n = int(data[0])
    W = int(data[1])
    items = []
    total_value = 0
    index = 2
    for i in range(n):
        w = int(data[index])
        v = int(data[index+1])
        index += 2
        items.append((w, v))
        total_value += v
        
    dp = [10**18] * (total_value + 1)
    dp[0] = 0
    
    for w, v in items:
        for j in range(total_value, v - 1, -1):
            if dp[j - v] + w < dp[j]:
                dp[j] = dp[j - v] + w
                
    ans = 0
    for j in range(total_value, -1, -1):
        if dp[j] <= W:
            ans = j
            break
            
    print(ans)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the number of items \(n\) and the capacity \(W\). The subsequent lines contain pairs of weights and values for each item.
2. **Initialization**: The `total_value` is computed as the sum of all item values. The DP array is initialized to a large number (effectively infinity) except for `dp[0]`, which is set to 0 (indicating zero value requires zero weight).
3. **Processing Items**: For each item, the DP array is updated in reverse order (from `total_value` down to the item's value). This ensures each item is only considered once. For each value `j`, if including the current item reduces the weight needed to achieve `j`, the DP array is updated.
4. **Finding the Result**: The solution is found by scanning the DP array from the highest value down to zero. The first value `j` for which `dp[j]` (the minimum weight) is within the capacity \(W\) is the answer, as it represents the highest achievable value under the weight constraint.

This approach efficiently handles the large capacity constraint by leveraging the bounded total value of items, making it feasible for the given problem constraints.