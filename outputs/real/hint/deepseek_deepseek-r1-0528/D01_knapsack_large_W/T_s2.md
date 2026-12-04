To solve this problem, we need to find the maximum total value of items that can be placed into a backpack without exceeding its weight capacity. Each item can be taken at most once. Given the constraints where the weight capacity \( W \) can be as large as \( 10^9 \) and the values are relatively small (up to \( 10^3 \) per item), a dynamic programming approach optimized for value rather than weight is suitable.

### Approach
1. **Problem Analysis**: The classic knapsack problem is solved using dynamic programming. However, due to the large possible value of \( W \) (up to \( 10^9 \)), we cannot use a DP array indexed by weight. Instead, we use a DP array where `dp[j]` represents the minimum weight required to achieve a total value \( j \).

2. **Intuition**: The solution involves iterating over each item and updating the DP array in reverse order (from the maximum possible value down to the value of the current item). This ensures that each item is only considered once.

3. **Algorithm Selection**:
   - **Initialization**: Calculate the total possible value by summing all item values. Initialize a DP array of size `total_value + 1` with a large number (infinity) to represent unreachable states, except for `dp[0]` which is 0 (indicating zero value requires zero weight).
   - **Processing Items**: For each item, update the DP array in reverse order. For each value \( j \) from `total_value` down to the current item's value \( v_i \), update `dp[j]` to be the minimum of its current value or `dp[j - v_i] + w_i`.
   - **Result Extraction**: After processing all items, the answer is the largest \( j \) such that `dp[j]` is less than or equal to \( W \).

4. **Complexity Analysis**: The algorithm runs in \( O(n \times \text{total\_value}) \), where \( n \) is the number of items and `total_value` is the sum of all item values. Given \( n \leq 100 \) and each \( v_i \leq 10^3 \), `total_value` is at most \( 100 \times 10^3 = 100,000 \), making the total operations around \( 100 \times 100,000 = 10,000,000 \), which is feasible.

### Solution Code
```python
def main():
    import sys
    data = sys.stdin.read().split()
    if not data:
        print(0)
        return
    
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
        
    if total_value == 0:
        print(0)
        return
        
    dp = [10**18] * (total_value + 1)
    dp[0] = 0
    
    for w_i, v_i in items:
        for j in range(total_value, v_i - 1, -1):
            if dp[j - v_i] + w_i < dp[j]:
                dp[j] = dp[j - v_i] + w_i
                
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
1. **Reading Input**: The input is read in one go for efficiency, especially given the constraints. The first two values are \( n \) (number of items) and \( W \) (weight capacity). The subsequent lines contain the weight and value of each item.
2. **Initial Checks**: If there are no items, the result is 0. If the total value of all items is 0, the result is also 0.
3. **DP Array Initialization**: The `dp` array is initialized to a large number (10^18) to represent unreachable states, except for `dp[0]` which is 0 (indicating zero value requires zero weight).
4. **Processing Items**: For each item, the DP array is updated in reverse order (from `total_value` down to the item's value). This ensures each item is only considered once in the knapsack.
5. **Finding the Result**: The solution is found by traversing the `dp` array from the highest value down to zero. The first value \( j \) where `dp[j]` is less than or equal to \( W \) is the answer, as it represents the maximum achievable value within the weight constraint.

This approach efficiently solves the knapsack problem by leveraging dynamic programming optimized for value rather than weight, making it feasible for large \( W \) values.