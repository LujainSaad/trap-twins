To solve the problem of calculating the total sum of the decimal digits for every integer from 1 to \( n \), we can follow a straightforward approach. The key steps are:

1. **Iterate through each integer from 1 to \( n \)**.
2. **Calculate the sum of the digits for each integer**.
3. **Accumulate these sums**.
4. **Return the total modulo \( 10^9 + 7 \)**.

Given the constraints (with \( n \) being as large as \( 10^6 \)), our approach will efficiently compute the digit sums using a simple loop and a helper function to sum the digits.

Here's the complete Python program that implements this logic:

```python
def digit_sum(x):
    total = 0
    while x > 0:
        total += x % 10
        x //= 10
    return total

def total_digit_sum(n):
    MOD = 10**9 + 7
    total_sum = 0
    for i in range(1, n + 1):
        total_sum += digit_sum(i)
        total_sum %= MOD  # Keep the sum within the modulo
    return total_sum

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    result = total_digit_sum(n)
    print(result)
```

### Explanation of the Code:

1. **Function `digit_sum(x)`**: This function computes the sum of the digits of the integer \( x \). It uses a while loop to extract each digit by taking the modulus with 10 and then dividing \( x \) by 10 until \( x \) becomes 0.

2. **Function `total_digit_sum(n)`**: This function calculates the total sum of the digit sums for all integers from 1 to \( n \). It initializes a total sum and iterates through each integer, calling `digit_sum(i)` to get the digit sum of \( i \). The result is kept within the bounds of \( 10^9 + 7 \) using the modulus operation.

3. **Main block**: The program reads the input, which is expected to be a single integer \( n \), and then calls `total_digit_sum(n)` to compute the result, which is printed out.

### Complexity:
- The time complexity is \( O(n \cdot d) \), where \( d \) is the average number of digits in numbers from 1 to \( n \). Since \( d \) is at most 7 for \( n \leq 10^6 \), this is efficient enough for our input limits. 

This solution efficiently computes the required total and handles the modulo operation to ensure we do not encounter integer overflow issues.