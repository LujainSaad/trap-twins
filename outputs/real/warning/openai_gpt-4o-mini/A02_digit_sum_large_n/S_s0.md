To solve the problem of calculating the sum of the digits of all integers from 1 to n, we can break down the task into manageable steps. The goal is to efficiently compute the sum of the digits for all numbers in the range without iterating through each number individually, especially since n can be as large as 1,000,000.

Here's a structured approach to solve the problem:

1. **Understanding the Problem**: We need to compute the sum of the digits for every integer from 1 to n and return the result modulo \(10^9 + 7\).

2. **Digit Sum Calculation**: For each number, we can compute the sum of its digits by converting it to a string or repeatedly extracting the last digit.

3. **Efficiency Consideration**: Instead of calculating the digit sum for each number individually, we can use a loop to iterate through each number and calculate its digit sum in a straightforward manner. Given the constraints, this approach will be efficient enough.

4. **Implementation**: We will read the input, compute the total sum of digits for all numbers from 1 to n, and print the result modulo \(10^9 + 7\).

Here’s the complete Python program implementing the above logic:

```python
def sum_of_digits(num):
    total = 0
    while num > 0:
        total += num % 10
        num //= 10
    return total

def chalkboard_numbers(n):
    MOD = 10**9 + 7
    total_sum = 0
    
    for i in range(1, n + 1):
        total_sum += sum_of_digits(i)
        total_sum %= MOD  # Keep the sum within the modulo to prevent overflow
    
    return total_sum

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    result = chalkboard_numbers(n)
    print(result)
```

### Explanation of the Code:

- **Function `sum_of_digits(num)`**: This function computes the sum of the digits of a given number `num`. It uses a loop to extract each digit by taking the modulus with 10 and then dividing the number by 10 until the number becomes zero.

- **Function `chalkboard_numbers(n)`**: This function calculates the total sum of digits for all numbers from 1 to n. It initializes a total sum and iterates through each number, adding the digit sum of each number to the total. The result is kept modulo \(10^9 + 7\) to ensure it doesn't exceed the limits.

- **Main Block**: The program reads the input value for n, calls the `chalkboard_numbers` function, and prints the result.

### Complexity:
The time complexity of this solution is O(n * d), where d is the average number of digits in the numbers from 1 to n. Given that n can be at most \(10^6\), this approach will run efficiently within the constraints.