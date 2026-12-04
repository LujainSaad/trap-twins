To solve the problem of calculating the total sum of the decimal digits for every integer from 1 to \( n \), we need an efficient approach, especially since \( n \) can be as large as \( 10^{18} \). A direct computation would be infeasible due to the sheer number of integers involved.

Instead, we can utilize a mathematical approach to count the contribution of each digit position across all numbers from 1 to \( n \). Here's a step-by-step breakdown of the approach:

1. **Digit Contribution**: For each digit position (units, tens, hundreds, etc.), we can compute how many times each digit (0-9) appears in that position across all numbers from 1 to \( n \).

2. **Counting Digits**: For a given digit position, we can determine how many complete sets of 10 contribute to that position and how many additional numbers contribute based on the remainder when divided by 10.

3. **Modular Arithmetic**: Since the result needs to be computed modulo \( 10^9 + 7 \), we will apply this modulus during our calculations to prevent overflow and ensure efficiency.

Here’s the complete Python program implementing this approach:

```python
def digit_sum(n):
    MOD = 10**9 + 7
    total_sum = 0
    factor = 1  # This represents the current digit position (1, 10, 100, ...)

    while factor <= n:
        lower_numbers = n - (n // factor) * factor  # Numbers below the current digit
        current_digit = (n // factor) % 10  # Current digit in the current position
        higher_numbers = n // (factor * 10)  # Numbers above the current digit

        # Contribution from higher numbers
        total_sum += higher_numbers * factor * 45  # Each digit 0-9 contributes 0+1+2+...+9 = 45
        total_sum %= MOD

        # Contribution from the current digit
        total_sum += current_digit * (current_digit * (current_digit - 1) // 2) * factor
        total_sum %= MOD

        # Contribution from lower numbers
        total_sum += current_digit * (lower_numbers + 1)
        total_sum %= MOD

        factor *= 10  # Move to the next digit position

    return total_sum

def main():
    import sys
    input = sys.stdin.read
    n = int(input().strip())
    result = digit_sum(n)
    print(result)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- **digit_sum(n)**: This function calculates the total digit sum for all numbers from 1 to \( n \).
  - It iterates over each digit position (units, tens, hundreds, etc.).
  - For each position, it calculates contributions from higher digits, the current digit, and lower digits.
  - The results are accumulated and taken modulo \( 10^9 + 7 \).
  
- **main()**: This function reads input, calls the `digit_sum` function, and prints the result.

### Complexity:
The algorithm runs in \( O(\log_{10}(n)) \) time, which is efficient enough given the constraints, as \( n \) can have at most 19 digits. This ensures that the solution is feasible even for the upper limit of \( n \).