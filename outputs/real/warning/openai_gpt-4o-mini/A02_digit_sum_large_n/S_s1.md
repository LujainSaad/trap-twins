To solve the problem of calculating the sum of the digits of all integers from 1 to `n`, we can break down the task into manageable steps. The goal is to efficiently compute the sum of the digits without explicitly iterating through each number and calculating its digits one by one, especially since `n` can be as large as \(10^6\).

### Steps to Solve the Problem:

1. **Understanding the Digit Sum**: For each integer from 1 to `n`, we need to compute the sum of its digits. For example, for `n = 12`, the numbers are 1, 2, ..., 12, and their digit sums are:
   - 1: 1
   - 2: 2
   - 3: 3
   - ...
   - 10: 1 (1 + 0)
   - 11: 2 (1 + 1)
   - 12: 3 (1 + 2)
   - Total: 51

2. **Efficient Calculation**: Instead of calculating the digit sum for each number individually, we can use a loop to iterate through each number, convert it to a string (or repeatedly divide by 10 to extract digits), and accumulate the digit sums.

3. **Modulo Operation**: Since the result can be large, we will take the result modulo \(10^9 + 7\) as required.

### Implementation:

Here's the complete Python program that implements the above logic:

```python
def sum_of_digits(n):
    MOD = 10**9 + 7
    total_sum = 0
    
    for i in range(1, n + 1):
        # Calculate the sum of digits of i
        digit_sum = sum(int(digit) for digit in str(i))
        total_sum = (total_sum + digit_sum) % MOD
    
    return total_sum

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    result = sum_of_digits(n)
    print(result)
```

### Explanation of the Code:

- **Function `sum_of_digits(n)`**: This function calculates the total sum of the digits for all integers from 1 to `n`.
  - We initialize `total_sum` to 0 and define `MOD` as \(10^9 + 7\).
  - We loop through each integer from 1 to `n`, convert it to a string to easily iterate over its digits, and compute the sum of its digits.
  - We update `total_sum` by adding the digit sum and taking modulo \(10^9 + 7\) to ensure we don't exceed the limit.

- **Main Block**: The program reads the input, calls the `sum_of_digits` function, and prints the result.

### Complexity:
The time complexity of this solution is \(O(n \cdot d)\), where \(d\) is the average number of digits in the numbers from 1 to `n`. Given that \(n\) can be at most \(10^6\), this approach is efficient enough for our constraints.