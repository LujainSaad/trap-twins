To solve this classic knapsack problem where the maximum weight capacity \( W \) can be as large as \( 10^9 \), we need an efficient approach that avoids the standard \( O(nW) \) dynamic programming solution, which would be infeasible for large \( W \). Instead, we leverage the fact that the total value of items is bounded (since each value \( v_i \) is at most \( 1000 \) and there are at most \( 100 \) items, making the maximum total value \( 100 \times 1000 = 100,000 \)).

### Approach
1. **Problem Analysis**: The problem requires selecting a subset of items such that their total weight does not exceed \( W \) and their total value is maximized. Each item can be used at most once.
2. **Key Insight**: Given the constraints on item values, we can use dynamic programming where the state \( dp[j] \) represents the minimum weight required to achieve a total value \( j \). This shifts the focus from weight to value, which is more manageable.
3. **Dynamic Programming Initialization**: Initialize a DP array \( dp \) where \( dp[0] = 0 \) (zero value requires zero weight) and all other entries are set to a large number (infinity), indicating initially unreachable states.
4. **Processing Items**: For each item, update the DP array in reverse order (from the current maximum achievable value down to the item's value). This ensures each item is only considered once.
5. **Result Extraction**: After processing all items, the solution is the largest value \( j \) such that \( dp[j] \leq W \).

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    W = int(data[1])
    items = []
    total_val = 0
    index = 2
    for i in range(n):
        w_i = int(data[index])
        v_i = int(data[index + 1])
        index += 2
        items.append((w_i, v_i))
        total_val += v_i

    max_val = 100000
    dp = [10**18] * (max_val + 1)
    dp[0] = 0
    
    current_sum = 0
    for w, v in items:
        current_sum += v
        end_val = min(current_sum, max_val)
        for j in range(end_val, v - 1, -1):
            if dp[j - v] + w < dp[j]:
                dp[j] = dp[j - v] + w

    search_end = min(current_sum, max_val)
    ans = 0
    for j in range(search_end, -1, -1):
        if dp[j] <= W:
            ans = j
            break
            
    print(ans)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first line contains \( n \) (number of items) and \( W \) (maximum weight capacity). Subsequent lines contain each item's weight \( w_i \) and value \( v_i \).
2. **Initialization**: The DP array `dp` is initialized to a large number (effectively infinity) except for `dp[0]` which is 0, representing the base case of zero value with zero weight.
3. **Processing Items**: For each item, the algorithm updates the DP array from the current maximum achievable value (capped at \( 100,000 \)) down to the item's value. This backward update ensures each item is only considered once in the knapsack.
4. **Finding the Result**: After processing all items, the solution is found by scanning the DP array from the highest value down to zero. The first value \( j \) for which \( dp[j] \leq W \) is the answer, representing the maximum achievable value within the weight constraint.

This approach efficiently handles the large \( W \) constraint by focusing on achievable values rather than weights, leveraging dynamic programming with a manageable state space. The complexity is \( O(n \times \text{max\_val}) \), which is feasible given the constraints.