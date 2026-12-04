To solve this problem, we need to compute the sum of the digit sums of all integers from 1 to n, then print the result modulo \(10^9 + 7\). The digit sum of a number is the sum of its individual digits. For example, the digit sum of 12 is \(1 + 2 = 3\).

### Approach
1. **Problem Analysis**: The task involves calculating the digit sum for each number from 1 to n and summing all these digit sums. Given that n can be as large as \(10^6\), an efficient approach is necessary to avoid excessive computation time.
2. **Dynamic Programming Insight**: Instead of computing the digit sum for each number independently (which would involve processing each digit of every number), we use dynamic programming to leverage previously computed results. The digit sum of a number \(i\) can be derived from the digit sum of \(i//10\) (the number formed by removing the last digit of \(i\)) plus the last digit of \(i\) (i.e., \(i \% 10\)).
3. **Efficiency**: This dynamic programming approach reduces the problem to a single pass through the numbers from 1 to n, with each digit sum computation being a constant-time operation. This results in an overall time complexity of \(O(n)\), which is efficient for \(n \leq 10^6\).
4. **Modulo Handling**: Since the result can be large, we take modulo \(10^9 + 7\) at each step to keep the intermediate results manageable and prevent integer overflow.

### Solution Code
```python
mod = 10**9 + 7

def main():
    n = int(input().strip())
    if n <= 0:
        print(0)
        return
    dp = [0] * (n + 1)
    total = 0
    for i in range(1, n + 1):
        dp[i] = dp[i // 10] + (i % 10)
        total = (total + dp[i]) % mod
    print(total)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Initialization**: We start by defining the modulo constant \(10^9 + 7\). The main function reads the integer \(n\) from input.
2. **Edge Case Handling**: If \(n\) is zero or negative, the result is zero since there are no numbers to process.
3. **Dynamic Programming Array**: We initialize an array `dp` of size \(n+1\) to store the digit sums of numbers from 0 to \(n\). The digit sum of 0 is trivially 0.
4. **Processing Numbers**: For each number \(i\) from 1 to \(n\):
   - The digit sum of \(i\) is computed as the digit sum of \(i//10\) (available from the `dp` array) plus the last digit of \(i\) (i.e., \(i \% 10\)).
   - The computed digit sum is added to the running total, which is taken modulo \(10^9 + 7\) at each step to ensure the result remains within bounds.
5. **Output**: After processing all numbers, the total sum modulo \(10^9 + 7\) is printed.

This approach efficiently computes the required sum by leveraging dynamic programming to avoid redundant calculations, ensuring optimal performance even for the upper constraint \(n = 10^6\).