To solve this problem, we need to maximize the total value of items selected such that their total weight does not exceed a given capacity \( W \). Each item can be taken at most once. Given the constraints where \( W \) can be as large as \( 10^9 \) and the values are relatively small (up to \( 10^3 \) per item), a dynamic programming approach based on values is more efficient than one based on weights.

### Approach
1. **Problem Analysis**: The classic 0-1 knapsack problem is solved using dynamic programming. However, due to the large constraint on \( W \) (up to \( 10^9 \)), a traditional DP array indexed by weight is infeasible. Instead, we leverage the fact that the total value of items is bounded by \( 100 \times 1000 = 100,000 \) (since there are at most 100 items, each with a value up to 1000).

2. **Dynamic Programming Setup**: We use a DP array where `dp[j]` represents the minimum weight required to achieve a total value \( j \). Initialize `dp[0]` to 0 (zero value requires zero weight) and all other entries to a large number (indicating initially unreachable states).

3. **Processing Items**: For each item, update the DP array in reverse order (from the current maximum achievable value down to zero) to avoid reprocessing the same item multiple times. For each value \( j \), if including the current item allows achieving value \( j + v_i \) with a lower weight, update `dp[j + v_i]`.

4. **Result Extraction**: After processing all items, the solution is the maximum value \( j \) for which `dp[j]` is less than or equal to \( W \). This is found by iterating from the maximum possible value down to zero.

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
        v = int(data[index + 1])
        index += 2
        items.append((w, v))
    
    max_val = 100000
    dp = [10**18] * (max_val + 1)
    dp[0] = 0
    current_max = 0
    
    for w, v in items:
        for j in range(current_max, -1, -1):
            if j + v > max_val:
                continue
            if dp[j] + w < dp[j + v]:
                dp[j + v] = dp[j] + w
        current_max = min(max_val, current_max + v)
    
    ans = 0
    for j in range(current_max, -1, -1):
        if dp[j] <= W:
            ans = j
            break
    print(ans)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of items) and \( W \) (maximum weight capacity). Subsequent lines provide the weight and value of each item.
2. **Initialization**: The `dp` array is initialized to a large number (10^18) to represent initially unreachable states, except for `dp[0]` which is 0 (achieving zero value requires zero weight).
3. **Processing Items**: For each item, the algorithm updates the `dp` array from the current maximum achievable value down to zero. This ensures each item is only considered once. For each value \( j \), if including the current item results in a lower weight to achieve value \( j + v_i \), the `dp` entry is updated.
4. **Finding the Result**: After processing all items, the solution is found by scanning from the highest achievable value down to zero. The first value \( j \) for which `dp[j]` (minimum weight) is within \( W \) is the answer.

This approach efficiently handles the large \( W \) constraint by focusing on the manageable total value space, leveraging dynamic programming to minimize the weight for each achievable value. The complexity is \( O(n \times \text{max\_val}) \), which is feasible given the constraints.