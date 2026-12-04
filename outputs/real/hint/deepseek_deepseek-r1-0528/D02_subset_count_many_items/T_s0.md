To solve this problem, we need to count the number of subsets of given positive integers that sum up to exactly a target value \( S \). The solution involves dynamic programming to efficiently compute the number of valid subsets without resorting to brute-force methods, which would be computationally infeasible for larger inputs.

### Approach
1. **Problem Analysis**: The problem requires counting subsets of an array of integers that sum exactly to \( S \). Given the constraints (up to 100 numbers and \( S \) up to 100,000), a brute-force approach is impractical. Instead, we use dynamic programming to build up the solution incrementally.
2. **Dynamic Programming Setup**: We initialize a DP array `dp` where `dp[j]` represents the number of subsets that sum to `j`. The size of this array is \( S + 1 \), initialized to zero except for `dp[0] = 1` (the empty subset sums to zero).
3. **Iterative Processing**: For each number in the input array, we update the DP array in reverse order (from \( S \) down to the current number). This ensures each number is only considered once per subset (avoiding reuse in the same subset).
4. **Efficiency Optimization**: To optimize, we maintain a running total of the cumulative sum of processed numbers. For each new number, we only update DP indices from the minimum of \( S \) or the current cumulative sum down to the current number. This reduces unnecessary iterations, especially when the cumulative sum is less than \( S \).
5. **Modulo Operation**: Since the result can be very large, all updates are performed modulo \( 10^9 + 7 \).

### Solution Code
```python
mod = 10**9 + 7

def main():
    import sys
    data = sys.stdin.read().split()
    n = int(data[0])
    S = int(data[1])
    arr = list(map(int, data[2:2+n]))
    
    dp = [0] * (S + 1)
    dp[0] = 1
    total = 0
    
    for num in arr:
        total_new = total + num
        start = min(S, total_new)
        for j in range(start, num - 1, -1):
            dp[j] = (dp[j] + dp[j - num]) % mod
        total = total_new
    
    print(dp[S] % mod)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The `dp` array is initialized to store counts of subsets summing to each possible value up to \( S \). The initial value `dp[0] = 1` accounts for the empty subset.
2. **Processing Each Number**: For each number in the input array:
   - **Update Cumulative Sum**: The cumulative sum (`total_new`) is updated to include the current number.
   - **Determine Start Index**: The start index for updating the DP array is the minimum of \( S \) and the current cumulative sum to avoid unnecessary updates beyond \( S \).
   - **Update DP Array in Reverse**: From the start index down to the current number, update `dp[j]` by adding the count of subsets that sum to `j - num` (indicating inclusion of the current number in those subsets).
3. **Output Result**: After processing all numbers, `dp[S]` contains the count of subsets that sum exactly to \( S \), printed modulo \( 10^9 + 7 \).

This approach efficiently computes the solution using dynamic programming with optimized iterations, ensuring it handles the problem constraints effectively.