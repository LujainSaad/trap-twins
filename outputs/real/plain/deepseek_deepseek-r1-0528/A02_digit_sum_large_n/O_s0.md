To solve this problem, we need to compute the total sum of the decimal digits of every integer from 1 to a given integer \( n \), and then output this total sum modulo \( 10^9 + 7 \). The solution involves efficiently calculating the digit sum for each number in the range and accumulating these sums.

### Approach
1. **Problem Analysis**: The task requires summing the digits of each number from 1 to \( n \) and then summing these individual digit sums. For example, for \( n = 12 \), the numbers are 1 through 12. The digit sums are 1, 2, 3, ..., 9, 1 (for 10), 2 (for 11), and 3 (for 12), totaling 51.
2. **Intuition**: The digit sum of a number \( i \) can be derived from the digit sum of \( i \) divided by 10 (i.e., \( i // 10 \)) plus the last digit of \( i \) (i.e., \( i \% 10 \)). This recurrence relation allows us to compute the digit sum of \( i \) efficiently if we already know the digit sum of \( i // 10 \).
3. **Algorithm Selection**: We use dynamic programming to store the digit sums of numbers from 1 to \( n \) in an array \( dp \). For each number \( i \) from 1 to \( n \), \( dp[i] = dp[i // 10] + (i \% 10) \). The total sum is accumulated by adding each \( dp[i] \) as we iterate through the numbers.
4. **Complexity Analysis**: The algorithm runs in \( O(n) \) time since each number from 1 to \( n \) is processed exactly once. The space complexity is \( O(n) \) due to the storage required for the \( dp \) array. Given \( n \) can be up to \( 10^6 \), both time and space complexities are feasible.

### Solution Code
```python
MOD = 10**9 + 7

def main():
    n = int(input().strip())
    dp = [0] * (n + 1)
    total = 0
    for i in range(1, n + 1):
        dp[i] = dp[i // 10] + (i % 10)
        total += dp[i]
    print(total % MOD)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Initialization**: The constant `MOD` is set to \( 10^9 + 7 \) for the final modulo operation. The input \( n \) is read from standard input.
2. **Dynamic Programming Setup**: An array `dp` of size \( n + 1 \) is initialized to store the digit sums of numbers from 0 to \( n \). The digit sum for 0 is trivially 0.
3. **Digit Sum Calculation**: For each number \( i \) from 1 to \( n \), the digit sum \( dp[i] \) is computed as the sum of the digit sum of \( i \) without its last digit (i.e., \( dp[i // 10] \)) and its last digit (i.e., \( i \% 10 \)).
4. **Total Accumulation**: The total sum of all digit sums is accumulated in the variable `total` during the iteration.
5. **Output**: The total sum modulo \( 10^9 + 7 \) is printed as the final result.

This approach efficiently computes the required total by leveraging dynamic programming to avoid recalculating digit sums, thus optimizing both time and space usage.