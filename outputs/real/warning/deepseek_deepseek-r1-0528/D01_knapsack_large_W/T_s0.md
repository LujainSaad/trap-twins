To solve this classic knapsack problem, we need to maximize the total value of items selected without exceeding a given weight capacity. Given the constraints where the number of items is small (up to 100) but the weight capacity can be very large (up to \(10^9\)), a dynamic programming approach based on values rather than weights is efficient.

### Approach
1. **Problem Analysis**: The problem requires selecting a subset of items such that their total weight does not exceed a given capacity \(W\) while maximizing the total value. Each item can be used at most once.
2. **Key Insight**: Since the maximum value per item is up to 1000 and there are up to 100 items, the total possible value is at most \(100 \times 1000 = 100,000\). This allows us to use a dynamic programming array where each index represents a achievable total value, storing the minimum weight required to achieve that value.
3. **Dynamic Programming Setup**: Initialize a DP array `dp` where `dp[j]` represents the minimum weight needed to achieve a total value \(j\). Initialize `dp[0]` to 0 (indicating zero value requires zero weight) and all other entries to a large number (indicating initially unreachable values).
4. **Processing Items**: For each item, update the DP array in reverse order (from the maximum achievable value down to the item's value) to ensure each item is only considered once. For each value \(j\), update `dp[j]` to be the minimum of its current value or `dp[j - v_i] + w_i` (the weight required to achieve value \(j\) by including the current item).
5. **Result Extraction**: After processing all items, traverse the DP array from the highest possible value down to zero. The first value \(j\) for which `dp[j]` is within the weight capacity \(W\) is the maximum achievable value.

### Solution Code
```python
import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    W = int(data[1])
    items = []
    total_val = 0
    index = 2
    for i in range(n):
        w = int(data[index])
        v = int(data[index + 1])
        index += 2
        items.append((w, v))
        total_val += v
    
    dp = [10**18] * (total_val + 1)
    dp[0] = 0
    
    for w, v in items:
        for j in range(total_val, v - 1, -1):
            if dp[j - v] + w < dp[j]:
                dp[j] = dp[j - v] + w
    
    ans = 0
    for j in range(total_val, -1, -1):
        if dp[j] <= W:
            ans = j
            break
    print(ans)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the number of items \(n\) and the weight capacity \(W\). Subsequent lines provide the weight \(w_i\) and value \(v_i\) for each item.
2. **Initialization**: The `dp` array is initialized to a large number (effectively infinity) to represent initially unreachable values, except for `dp[0]` which is set to 0 (zero value requires zero weight).
3. **Processing Items**: For each item, the algorithm updates the `dp` array in reverse order (from the total value down to the item's value). This ensures each item is only considered once per value calculation.
4. **Finding the Result**: The algorithm then checks the `dp` array from the highest possible value down to zero. The first value \(j\) for which `dp[j]` (the minimum weight required) is within the capacity \(W\) is the answer, printed immediately upon finding.

This approach efficiently leverages the manageable total value (up to 100,000) to solve the knapsack problem without directly handling the potentially enormous weight capacity (up to \(10^9\)). The complexity is \(O(n \times \text{total\_value})\), which is feasible given the constraints.