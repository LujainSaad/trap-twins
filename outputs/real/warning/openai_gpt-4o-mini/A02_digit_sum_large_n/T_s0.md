To solve the problem of calculating the total sum of the decimal digits for every integer from 1 to \( n \), we need an efficient approach due to the constraint that \( n \) can be as large as \( 10^{18} \). A direct iteration from 1 to \( n \) would be computationally infeasible.

### Approach

1. **Digit Contribution**: Instead of iterating through each number, we can analyze how each digit contributes to the total sum of digits across all numbers from 1 to \( n \).
  
2. **Positional Contribution**: We can break down the contribution of each digit position (units, tens, hundreds, etc.) separately. For each digit position, we can calculate how many times each digit (0-9) appears in that position across all numbers from 1 to \( n \).

3. **Mathematical Breakdown**:
   - For each digit position \( d \):
     - Determine how many complete sets of \( 10^{d+1} \) fit into \( n \).
     - Calculate the contribution of the digits from the complete sets and the remaining part.
   - Sum these contributions for all digit positions until \( n \) is exhausted.

4. **Modulo Operation**: Since the result can be large, we will take results modulo \( 10^9 + 7 \).

### Implementation

Here is the complete Python program that implements the above logic:

```python
def digit_sum(n):
    MOD = 10**9 + 7
    total_sum = 0
    factor = 1  # This will represent the current digit position (1, 10, 100, ...)
    
    while factor <= n:
        lower_numbers = n - (n // factor) * factor  # Numbers lower than the current digit position
        current_digit = (n // factor) % 10  # The digit at the current position
        higher_numbers = n // (factor * 10)  # Numbers higher than the current digit position
        
        # Contribution from higher numbers
        total_sum += higher_numbers * factor * 45  # Each digit 0-9 contributes 45 to the sum
        total_sum %= MOD
        
        # Contribution from the current digit
        total_sum += current_digit * (current_digit - 1) // 2 * factor  # Sum of digits less than current_digit
        total_sum %= MOD
        
        # Contribution from the lower numbers
        total_sum += current_digit * (lower_numbers + 1)  # Current digit contributes to all lower numbers
        total_sum %= MOD
        
        factor *= 10  # Move to the next digit position
    
    return total_sum

# Read input
n = int(input().strip())
# Calculate and print the result
print(digit_sum(n))
```

### Explanation of the Code:

- The function `digit_sum(n)` computes the total digit sum for all numbers from 1 to \( n \).
- We iterate over each digit position using a `factor` that starts at 1 (units place) and increases by a factor of 10 each iteration.
- For each position, we calculate:
  - The contribution from higher digits.
  - The contribution from the current digit.
  - The contribution from lower digits.
- Finally, we return the total sum modulo \( 10^9 + 7 \).

This approach efficiently computes the desired result without needing to iterate through all numbers, making it feasible for very large values of \( n \).