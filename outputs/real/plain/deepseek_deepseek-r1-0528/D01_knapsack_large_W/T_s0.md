
To solve this problem, we need to maximize the total value of items selected such that their combined weight does not exceed a given capacity. Given the constraints where the number of items is small (up to 100) but the capacity can be very large (up to \(10^9\)), a dynamic programming approach based on values rather than weights is efficient.

### Approach
1. **Problem Analysis**: The classic knapsack problem involves selecting items to maximize value without exceeding a weight limit. However, traditional dynamic programming that iterates over weights is infeasible here due to the large capacity \(W\). Instead, we leverage the fact that the total value of items is manageable (up to \(100 \times 1000 = 100,000\)).

2. **Dynamic Programming Setup**: We use a dynamic programming array `dp` where `dp[j]` represents the minimum weight required to achieve a total value \(j\). Initialize `dp[0]` to 0 (zero value requires zero weight) and all other entries to a large number (indicating initially unreachable values).

3. **Processing Items**: For each item, update the `dp` array in reverse order (from the maximum possible value down to the item's value). This ensures each item is only considered once. For each value \(j\), if including the current item allows achieving \(j\) with less weight, update `dp[j]`.

4. **Result Extraction**: After processing all items, the solution is the highest value \(j\) for which `dp[j]` is within the weight limit \(W\). This is found by iterating from the maximum possible value downwards until the first valid \(j\) is encountered.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    W = int(data[1])
    items = []
    index = 2
    total_value = 0
    for _ in range(n):
        w = int(data[index])
        v = int(data[index + 1])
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
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are the number of items \(n\) and the weight capacity \(W\). Subsequent lines provide each item's weight and value.
2. **Initial Setup**: The total possible value of all items is computed to size the dynamic programming array `dp`, which tracks the minimum weight needed for each possible value.
3. **Dynamic Programming Update**: For each item, the `dp` array is updated in reverse to avoid reprocessing the same item multiple times. This step ensures that each value entry reflects the minimal weight achievable by either including or excluding the current item.
4. **Finding the Result**: The solution is derived by scanning the `dp` array from the highest value downwards. The first entry where the required weight is within the capacity \(W\) gives the optimal solution, which is printed as the result.

This approach efficiently handles the problem constraints by focusing on achievable values rather than iterating over the potentially enormous weight capacity, making it feasible for large \(W\).