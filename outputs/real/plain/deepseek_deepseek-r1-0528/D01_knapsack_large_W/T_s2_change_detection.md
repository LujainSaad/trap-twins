The problem is indeed a well-known **0/1 Knapsack Problem**. Below are the key similarities and differences compared to the classic version:

### Similarities
1. **Core Problem**: Select a subset of items to maximize total value without exceeding a weight capacity.
2. **Item Constraints**: Each item can be taken at most once (0/1 property).

### Differences
1. **Constraints on Input Values**:
   - **Classic Knapsack**: Typically handles moderate values for both weight capacity `W` and item weights `w_i` (e.g., `W ≤ 10^4`).
   - **This Version**: 
     - Weight capacity `W` can be very large (**up to `10^9`**).
     - Item values `v_i` are bounded (**up to `1,000`**), and the number of items `n` is small (**up to `100`**).

2. **Feasibility of Solutions**:
   - **Classic Solution**: Uses dynamic programming over weights (DP array size `O(n*W)`), which becomes infeasible here due to large `W`.
   - **This Version**: Uses dynamic programming over **total possible value** (sum of all item values), which is at most `100 * 1,000 = 100,000`. This is computationally feasible.

### Solution Approach
The solution leverages the bounded total value (`max_total_value = 100,000`) to:
1. Track the **minimum weight required to achieve each possible value**.
2. Iterate backwards through values to find the highest value achievable within weight capacity `W`.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    W = int(data[1])
    items = []
    total_value = 0
    index = 2
    for i in range(n):
        w_i = int(data[index])
        v_i = int(data[index+1])
        index += 2
        items.append((w_i, v_i))
        total_value += v_i
        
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
1. **Reading Input**: Parses `n` (number of items) and `W` (knapsack capacity), followed by each item's weight and value.
2. **Initialization**:
   - `total_value`: Sum of all item values (capped at 100,000).
   - `dp[j]`: Minimum weight needed to achieve value `j` (initialized to a large number except `dp[0] = 0`).
3. **Processing Items**:
   - For each item, update `dp` backwards to avoid reprocessing the same item.
   - For each value `j`, update `dp[j]` if including the current item reduces the weight needed.
4. **Result Extraction**: The highest value `j` where `dp[j] ≤ W` is the answer.

This approach efficiently handles large `W` by focusing on manageable total values, leveraging the problem's unique constraints.