To solve this problem, we need to compute the sum of the digit sums of all integers from 1 to n, inclusive. The digit sum of a number is the sum of its individual digits. For example, the digit sum of 12 is 1 + 2 = 3. The challenge is to compute this sum efficiently for large values of n (up to 1,000,000) and output the result modulo \(10^9 + 7\).

### Approach
1. **Problem Analysis**: The problem requires summing the digit sums of all numbers from 1 to n. The straightforward approach of iterating through each number and calculating its digit sum individually would be too slow for large n (up to \(10^6\)) because each digit sum calculation takes \(O(\log_{10} n)\) time, leading to an overall time complexity of \(O(n \log n)\).

2. **Optimization Insight**: We can optimize the solution using dynamic programming (DP). The key observation is that the digit sum of a number `i` can be derived from the digit sum of `i//10` (the number formed by removing the last digit of `i`) plus the last digit of `i` (i.e., `i % 10`). This allows us to compute the digit sum of each number in constant time using precomputed results.

3. **Dynamic Programming Setup**: We initialize a DP array `dp` where `dp[i]` stores the digit sum of `i`. For each number `i` from 1 to n, `dp[i]` is computed as `dp[i // 10] + (i % 10)`. This leverages the fact that the digit sum of `i` is the digit sum of the number formed by its digits except the last one, plus the last digit itself.

4. **Summation**: As we compute each `dp[i]`, we add it to a running total. Finally, we take the total modulo \(10^9 + 7\) and print the result.

### Solution Code
```python
mod = 10**9 + 7
n = int(input().strip())
dp = [0] * (n + 1)
total = 0
for i in range(1, n + 1):
    dp[i] = dp[i // 10] + (i % 10)
    total += dp[i]
print(total % mod)
```

### Explanation
1. **Initialization**: We start by defining the modulus value \(10^9 + 7\) and reading the input integer `n`.
2. **DP Array Setup**: We initialize a DP array `dp` of size `n + 1` with zeros. This array will store the digit sums of numbers from 0 to `n`.
3. **Digit Sum Calculation**: For each number `i` from 1 to `n`:
   - The digit sum of `i` (`dp[i]`) is computed as the digit sum of `i // 10` (the number formed by removing the last digit of `i`) plus the last digit of `i` (`i % 10`).
   - This value is added to a running total.
4. **Output**: After processing all numbers, the total sum of digit sums is printed modulo \(10^9 + 7\).

This approach efficiently computes the required sum using dynamic programming, reducing the time complexity to \(O(n)\) and space complexity to \(O(n)\), which is optimal for the given constraints.