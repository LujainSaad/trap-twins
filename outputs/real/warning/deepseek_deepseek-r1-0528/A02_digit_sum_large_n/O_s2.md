To solve this problem, we need to compute the sum of the decimal digits of every integer from 1 to n, then print the total of all these digit sums modulo \(10^9 + 7\). The solution involves iterating through each number from 1 to n, summing its digits, and accumulating these sums. The final result is the accumulated sum modulo \(10^9 + 7\).

### Approach
1. **Problem Analysis**: The task requires processing each number from 1 to n, extracting each digit of the number, summing these digits, and adding this sum to a running total. The challenge is to efficiently compute this total for large n (up to \(10^6\)) without excessive computational overhead.
2. **Intuition**: For each number, we can repeatedly extract the last digit (using modulo 10), add it to the sum, and then remove this digit (using integer division by 10). This process continues until the number becomes zero.
3. **Algorithm Selection**: The algorithm involves a simple loop from 1 to n. For each number in this range, we decompose it into its digits, sum them, and add this sum to a cumulative total. The modulo operation is applied to the final total to ensure it fits within the constraints.
4. **Optimization**: The inner loop processes each digit of the current number. Since each number has at most 7 digits (for \(n = 10^6\)), the total operations are manageable (approximately \(7 \times 10^6\) operations), which is efficient for Python.
5. **Complexity Analysis**: The algorithm runs in \(O(n \times d)\) time, where \(d\) is the average number of digits per number. For \(n = 10^6\), \(d\) is at most 7, leading to \(7 \times 10^6\) operations, which is feasible. The space complexity is \(O(1)\) as we only store the cumulative total.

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
1. **Initialization**: The modulo value \(10^9 + 7\) is stored in `mod`. The input integer `n` is read from standard input.
2. **Loop Through Numbers**: For each integer `i` from 1 to `n`:
   - **Digit Extraction**: The inner `while` loop processes each digit of `i` by repeatedly taking the last digit (using `num % 10`) and adding it to `total`.
   - **Update Number**: The number is then updated by removing its last digit (using `num //= 10`).
3. **Modulo Operation**: After processing all numbers, the total sum is taken modulo \(10^9 + 7\) to ensure the result is within the required range.
4. **Output**: The final result is printed.

This approach efficiently computes the sum of all digits for numbers from 1 to n by leveraging simple arithmetic operations and modular arithmetic, ensuring correctness and performance within the problem constraints.