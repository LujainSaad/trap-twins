To solve the problem of calculating the total sum of the decimal digits for all integers from 1 to n, where n can be as large as \(10^{18}\), we need an efficient approach since iterating through all numbers up to n is not feasible.

### Approach:

1. **Understanding Digit Contribution**:
   - Each digit position (units, tens, hundreds, etc.) contributes to the overall digit sum in a predictable pattern. For example, in the range from 1 to 999, each digit from 0 to 9 appears in each position a certain number of times.

2. **Counting Digit Contributions**:
   - For each digit position, we can calculate how many times each digit (0-9) appears and what their contributions are to the total sum.
   - We can break down the number into its digits and analyze how many complete sets of 10, 100, etc., fit into n.

3. **Modular Arithmetic**:
   - Since the result needs to be modulo \(10^9 + 7\), we will apply this modulus during our calculations to prevent overflow and adhere to the problem constraints.

### Implementation:

The following Python code implements the above logic:

```python
def digit_sum(n):
    MOD = 10**9 + 7
    total_sum = 0
    factor = 1  # This represents the current digit place (1, 10, 100, ...)
    
    while factor <= n:
        lower_numbers = n - (n // factor) * factor  # Numbers below the current digit place
        current_digit = (n // factor) % 10  # The current digit we are analyzing
        higher_numbers = n // (factor * 10)  # Numbers above the current digit place
        
        # Contribution from higher numbers
        total_sum += higher_numbers * factor * 45  # Each digit 0-9 contributes 0+1+2+...+9 = 45
        total_sum %= MOD
        
        # Contribution from the current digit
        for digit in range(current_digit):
            total_sum += (higher_numbers * factor + factor) * digit
            total_sum %= MOD
            
        # Contribution from the current digit itself
        total_sum += (lower_numbers + 1) * current_digit
        total_sum %= MOD
        
        factor *= 10  # Move to the next digit place
    
    return total_sum

# Read input
n = int(input().strip())
# Calculate and print the result
print(digit_sum(n))
```

### Explanation of the Code:
- The function `digit_sum(n)` computes the total digit sum for all numbers from 1 to n.
- It iterates over each digit place (units, tens, hundreds, etc.) and calculates contributions from:
  - Higher digits (those to the left of the current digit).
  - The current digit itself.
  - Lower digits (those to the right of the current digit).
- The results are accumulated and taken modulo \(10^9 + 7\) to ensure we stay within bounds.
- Finally, the program reads an integer from input, computes the digit sum, and prints the result.

This approach efficiently computes the required sum without directly iterating through all numbers, making it feasible for very large values of n.