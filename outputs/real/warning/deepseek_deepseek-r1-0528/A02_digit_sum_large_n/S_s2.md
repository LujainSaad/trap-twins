To solve this problem, we need to compute the sum of the digit sums of all integers from 1 to a given number \( n \). The digit sum of a number is the sum of its individual digits. For example, the digit sum of 12 is 1 + 2 = 3. The solution involves iterating through each number from 1 to \( n \), calculating the digit sum for each number, and accumulating these sums. The final result should be printed modulo \( 10^9 + 7 \).

### Approach
1. **Problem Analysis**: The task requires summing the digit sums of all integers from 1 to \( n \). Given that \( n \) can be as large as \( 10^6 \), the solution must efficiently handle the upper constraint without excessive computation time or memory usage.
2. **Intuition**: For each number from 1 to \( n \), decompose the number into its individual digits, sum these digits, and add this sum to a running total. The digit decomposition can be efficiently performed using modulo and division operations.
3. **Algorithm Selection**: The straightforward approach involves iterating through each number from 1 to \( n \). For each number, repeatedly extract the last digit using modulo 10, add it to the current digit sum, and then remove this digit using integer division by 10. This process continues until the number becomes zero.
4. **Optimization**: Although alternative methods (like dynamic programming) exist, the direct iteration and digit decomposition method is efficient for \( n \leq 10^6 \). The inner loop for digit decomposition runs in \( O(\log_{10} n) \) time per number, resulting in an overall complexity of \( O(n \log n) \), which is feasible for the given constraints.
5. **Complexity Analysis**: The algorithm processes each number from 1 to \( n \), and for each number, it processes each digit. The number of digits per number is \( \log_{10} n \), leading to a total of approximately \( O(n \log n) \) operations. For \( n = 10^6 \), this is about 6 million operations, which is efficient in Python.

### Solution Code
```python
mod = 10**9 + 7
n = int(input().strip())
total = 0
for i in range(1, n + 1):
    num = i
    while num:
        total += num % 10
        num //= 10
total %= mod
print(total)
```

### Explanation
1. **Initialization**: The modulus value \( 10^9 + 7 \) is defined to ensure the result is within the required range. The input \( n \) is read from standard input.
2. **Iteration and Digit Sum Calculation**: For each integer \( i \) from 1 to \( n \):
   - Initialize a temporary variable `num` to \( i \).
   - While `num` is non-zero, add the last digit of `num` (obtained via `num % 10`) to the running total.
   - Remove the last digit from `num` by integer division (`num //= 10`).
3. **Modulus Operation**: After processing all numbers, the total sum is taken modulo \( 10^9 + 7 \) to ensure the result adheres to the problem constraints.
4. **Output**: The final result is printed.

This approach efficiently computes the sum of digit sums for all numbers from 1 to \( n \) using straightforward iteration and digit decomposition, ensuring optimal performance for the given problem constraints.