To solve this problem, we need to compute the total sum of the decimal digits of all integers from 1 to \( n \), where \( n \) can be as large as \( 10^{18} \). Given the constraints, a brute-force approach is infeasible. Instead, we use a digit dynamic programming (digit DP) approach to efficiently compute the sum by breaking down the problem into manageable subproblems.

### Approach
1. **Problem Analysis**: The task involves summing the digits of all numbers from 1 to \( n \). For large \( n \) (up to \( 10^{18} \)), we need an efficient method to avoid iterating through each number individually.
2. **Digit Dynamic Programming (Digit DP)**: This technique processes each digit of \( n \) from left to right, keeping track of:
   - **Position (i)**: The current digit being processed.
   - **Tight Constraint (tight)**: A boolean indicating whether the digits chosen so far match the corresponding digits in \( n \). This affects the range of digits we can choose next.
   - **Started (started)**: A boolean indicating whether non-zero digits have been chosen. This helps skip leading zeros which do not contribute to the digit sum.
3. **Recursive DP Function**: The function `dp(i, tight, started)` returns a tuple `(count, total_sum)`:
   - **count**: The number of valid numbers from the current position to the end.
   - **total_sum**: The sum of digits for these numbers.
4. **Base Case**: When all digits are processed (i.e., \( i = \text{length of } n \)), return `(1, 0)` representing one valid number (the empty suffix) with digit sum 0.
5. **Recursive Case**: For each digit from 0 to the current upper bound (determined by the tight constraint), update the state:
   - If the number hasn't started and the current digit is 0, continue without adding the digit.
   - Otherwise, mark the number as started, add the current digit's contribution, and proceed to the next digit.
6. **Modulo Handling**: Since the result can be very large, all operations are performed modulo \( 10^9 + 7 \).

### Solution Code
```python
mod = 10**9 + 7

def main():
    s = input().strip()
    m = len(s)
    
    from functools import lru_cache
    
    @lru_cache(maxsize=None)
    def dp(i, tight, started):
        if i == m:
            return (1, 0)
        cnt = 0
        sm = 0
        upper_bound = int(s[i]) if tight else 9
        for d in range(0, upper_bound + 1):
            new_tight = tight and (d == upper_bound)
            if not started and d == 0:
                cnt_next, sum_next = dp(i + 1, new_tight, False)
                cnt = (cnt + cnt_next) % mod
                sm = (sm + sum_next) % mod
            else:
                cnt_next, sum_next = dp(i + 1, new_tight, True)
                cnt = (cnt + cnt_next) % mod
                temp = (d * cnt_next) % mod
                sm = (sm + temp + sum_next) % mod
        return (cnt % mod, sm % mod)
    
    ans = dp(0, True, False)[1]
    print(ans)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Initialization**: The modulus \( 10^9 + 7 \) is defined. The input string \( s \) is read, and its length \( m \) is determined.
2. **Digit DP Function**: The `dp` function uses memoization to store results of subproblems. It processes each digit position \( i \):
   - **Base Case**: When \( i \) reaches \( m \), return `(1, 0)` (one valid number with digit sum 0).
   - **Recursive Processing**: For each digit \( d \) from 0 to the current upper bound:
     - **Tight Constraint Update**: `new_tight` is updated if the current digits still match the prefix of \( n \).
     - **Leading Zeros Handling**: If the number hasn't started and \( d = 0 \), skip adding the digit and proceed.
     - **Non-zero Digit Handling**: Mark the number as started, add \( d \) multiplied by the count of valid suffixes, and add the sum from the suffixes.
3. **Result Extraction**: The result is obtained by calling `dp(0, True, False)` to start processing from the first digit with tight constraint and no digits chosen yet. The second element of the tuple (total digit sum) is printed.

This approach efficiently computes the digit sum by leveraging digit DP, avoiding brute-force iteration, and handling large numbers with modulo operations.