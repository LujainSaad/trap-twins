To solve the problem of calculating the sum of the digits of all integers from 1 to n, we can break down the task into manageable steps. The goal is to efficiently compute the sum of the digits for all numbers in the range without explicitly iterating through each number and calculating its digits one by one, especially since n can be as large as 1,000,000.

Here's a structured approach to solve the problem:

1. **Understanding the Problem**: We need to sum the digits of all integers from 1 to n. For example, for n = 12, the digits of the numbers are:
   - 1 → 1
   - 2 → 2
   - 3 → 3
   - ...
   - 10 → 1 + 0 = 1
   - 11 → 1 + 1 = 2
   - 12 → 1 + 2 = 3
   The total sum is 1 + 2 + 3 + ... + 9 + 1 + 2 + 3 = 51.

2. **Efficient Calculation**: Instead of calculating the sum of digits for each number individually, we can use a loop to iterate through each number from 1 to n, convert it to a string to easily access its digits, and sum them up.

3. **Modulo Operation**: Since the result can be large, we will take the result modulo \(10^9 + 7\) as specified.

Here is the complete Python program that implements this logic:

```python
def sum_of_digits(n):
    total_sum = 0
    MOD = 10**9 + 7
    
    for i in range(1, n + 1):
        total_sum += sum(int(digit) for digit in str(i))
        total_sum %= MOD  # Keep the sum within the modulo
    
    return total_sum

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    result = sum_of_digits(n)
    print(result)
```

### Explanation of the Code:
- **Function `sum_of_digits(n)`**: This function calculates the total sum of the digits for all numbers from 1 to n.
  - We initialize `total_sum` to 0 and define `MOD` as \(10^9 + 7\).
  - We loop through each number from 1 to n, convert the number to a string, and sum its digits using a generator expression.
  - We take the modulo of `total_sum` at each step to ensure we do not exceed the limit.
  
- **Main Block**: This part reads the input (the integer n), calls the `sum_of_digits` function, and prints the result.

### Complexity:
- The time complexity of this solution is O(n * d), where d is the average number of digits in the numbers from 1 to n. Given that n can be up to 1,000,000, this approach is efficient enough for our constraints.