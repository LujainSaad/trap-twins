To solve this problem, we need to find the maximum value achievable by selecting a subset of items such that their total weight does not exceed a given capacity. This is a classic 0-1 knapsack problem, where each item can be taken at most once. 

### Approach
1. **Problem Analysis**: The problem involves selecting items with given weights and values to maximize the total value without exceeding a weight capacity. The constraints are:
   - Number of items, \( n \), is up to 100.
   - Maximum weight capacity, \( W \), is up to \( 10^5 \).
   - Each item's weight \( w_i \) is between 1 and \( W \), and its value \( v_i \) is up to \( 10^9 \).

2. **Dynamic Programming (DP) Setup**: We use a DP array `dp` of size \( W + 1 \) where `dp[j]` represents the maximum value achievable with a weight capacity of \( j \). Initialize all elements to 0, indicating that initially, no items are selected, so the value is 0 for any capacity.

3. **DP Array Update**: For each item, update the DP array in reverse order (from \( W \) down to the item's weight \( w_i \)). This ensures that each item is only considered once. For each capacity \( j \), if including the current item provides a higher value than the current `dp[j]`, update `dp[j]` to `dp[j - w_i] + v_i`.

4. **Result Extraction**: After processing all items, `dp[W]` will hold the maximum value achievable without exceeding the weight capacity \( W \).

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
    
    dp = [0] * (W + 1)
    
    for w, v in items:
        for j in range(W, w - 1, -1):
            if dp[j] < dp[j - w] + v:
                dp[j] = dp[j - w] + v
                
    print(dp[W])

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of items) and \( W \) (weight capacity). The subsequent lines contain pairs of \( w_i \) (weight) and \( v_i \) (value) for each item.
2. **Initialization**: The DP array `dp` is initialized to zeros, with a length of \( W + 1 \). This array will store the maximum value achievable for each possible weight capacity up to \( W \).
3. **Processing Items**: For each item, the algorithm updates the DP array from the highest capacity \( W \) down to the item's weight \( w_i \). This backward update ensures each item is only considered once per capacity.
4. **Updating DP Array**: For each capacity \( j \), if including the current item (thus adding its value \( v_i \) and subtracting its weight \( w_i \) from the current capacity) results in a higher value than the current `dp[j]`, the value is updated.
5. **Output Result**: After processing all items, the value at `dp[W]` is printed, representing the maximum value achievable without exceeding the weight capacity \( W \).

This approach efficiently solves the 0-1 knapsack problem using dynamic programming with a time complexity of \( O(n \times W) \) and a space complexity of \( O(W) \), which is optimal given the problem constraints.