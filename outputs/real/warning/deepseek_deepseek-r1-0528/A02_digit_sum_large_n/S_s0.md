To solve this problem, we need to compute the sum of the digits of all integers from 1 to a given number \( n \). The result should be printed modulo \( 10^9 + 7 \). 

### Approach
1. **Problem Analysis**: The task involves iterating through each number from 1 to \( n \), summing the digits of each number, and accumulating these sums. The challenge is to efficiently compute this sum, especially since \( n \) can be as large as \( 10^6 \).
2. **Intuition**: For each number \( i \) in the range [1, \( n \)], we decompose \( i \) into its individual digits. This decomposition is done by repeatedly taking the modulus 10 (to get the last digit) and then dividing the number by 10 (to remove the last digit). The sum of these digits for each number \( i \) is added to a running total.
3. **Algorithm Selection**: The straightforward approach is chosen due to its simplicity and efficiency. For each number \( i \), a while loop extracts each digit, adds it to the total, and then proceeds to the next number. This approach efficiently handles the constraints with a time complexity of \( O(n \log_{10} n) \), which is feasible for \( n \leq 10^6 \).
4. **Optimization**: The solution avoids unnecessary operations by directly processing each number without converting it to a string, thus optimizing both time and space. The modulus operation is applied once at the end since the maximum possible sum (27,000,001 for \( n = 10^6 \)) is less than \( 10^9 + 7 \).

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
1. **Reading Input**: The input consists of a single integer \( n \), which is read from standard input.
2. **Initialization**: A variable `total` is initialized to 0 to accumulate the sum of the digits of all numbers from 1 to \( n \).
3. **Processing Each Number**: For each number \( i \) from 1 to \( n \):
   - The number \( i \) is decomposed into its digits by repeatedly taking the modulus 10 (to get the last digit) and then dividing by 10 (to remove the last digit).
   - Each digit encountered is added to `total`.
4. **Modulo Operation**: After processing all numbers, the total sum is taken modulo \( 10^9 + 7 \) to ensure the result is within the required constraints.
5. **Output**: The final result is printed.

This approach efficiently computes the desired sum by leveraging simple arithmetic operations, ensuring optimal performance even for the upper constraint of \( n = 10^6 \). The solution is both time-efficient and easy to understand.