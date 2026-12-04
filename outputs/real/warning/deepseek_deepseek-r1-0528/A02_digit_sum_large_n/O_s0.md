To solve this problem, we need to compute the total sum of the decimal digits of all integers from 1 to n, inclusive, and then print the result modulo \(10^9 + 7\). Given the constraints (1 ≤ n ≤ \(10^6\)), we need an efficient solution that avoids excessive computation time.

### Approach
1. **Problem Analysis**: The task involves summing the digits of each number from 1 to n. For example, the digit sum of 12 is 1 + 2 = 3. The total digit sum for numbers 1 to 12 is 51.
2. **Intuition**: A brute-force approach would iterate through each number from 1 to n, compute the sum of its digits, and accumulate the total. However, for \(n = 10^6\), this approach would perform approximately 7 million operations (since each number has up to 7 digits), which is feasible in Python.
3. **Optimization Insight**: Instead of processing each digit individually for every number, we can use dynamic programming (DP) to compute the digit sums more efficiently. The digit sum of a number \(i\) can be derived from the digit sum of \(i//10\) (the number formed by removing the last digit) plus the last digit of \(i\) (i.e., \(i \% 10\)).
4. **Algorithm Selection**: We use a DP array where \(dp[i]\) stores the digit sum of \(i\). For each \(i\) from 1 to \(n\), \(dp[i] = dp[i // 10] + (i \% 10)\). This approach reduces the problem to \(O(n)\) time complexity with \(O(n)\) space complexity.
5. **Modulo Handling**: The result can be as large as \(54 \times 10^6\) (since the maximum digit sum for any number up to \(10^6\) is 54), which is less than \(10^9 + 7\). Thus, we apply the modulo operation once at the end.

### Solution Code
```python
mod = 10**9 + 7

def main():
    n = int(input().strip())
    if n == 0:
        print(0)
        return
        
    dp = [0] * (n + 1)
    total = 0
    for i in range(1, n + 1):
        dp[i] = dp[i // 10] + (i % 10)
        total += dp[i]
        
    total %= mod
    print(total)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Initialization**: The modulo value \(10^9 + 7\) is defined. The input \(n\) is read, and if \(n\) is 0, the output is 0.
2. **Dynamic Programming Setup**: An array \(dp\) of size \(n + 1\) is initialized to store the digit sums. The variable `total` accumulates the sum of all digit sums.
3. **DP Array Population**: For each integer \(i\) from 1 to \(n\):
   - The digit sum of \(i\) is computed as \(dp[i // 10] + (i \% 10)\). This leverages the fact that the digit sum of \(i\) is the digit sum of the number formed by removing its last digit plus its last digit.
   - The computed digit sum is added to `total`.
4. **Modulo Operation**: After processing all numbers, `total` is taken modulo \(10^9 + 7\) to ensure the result is within the required range.
5. **Output**: The final result is printed.

This approach efficiently computes the total digit sum using dynamic programming, reducing the problem to linear time complexity while handling large numbers appropriately with modulo arithmetic.