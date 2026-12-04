To solve the problem of calculating the total sum of the decimal digits for every integer from 1 to \( n \) (where \( n \) can be as large as \( 10^{18} \)), we need an efficient approach since iterating through each number would be computationally infeasible.

### Approach

1. **Digit Contribution**: Instead of calculating the digit sum for each number individually, we can analyze how many times each digit contributes to the total sum across all numbers from 1 to \( n \).
  
2. **Break Down the Problem**: We can break down the problem by considering the contribution of each digit position (units, tens, hundreds, etc.) separately.

3. **Mathematical Formulation**:
   - For each digit position, calculate how many complete sets of numbers contribute to that position and how many additional numbers contribute partially.
   - For each complete set, the contribution can be calculated based on the digit's place value.

4. **Modulo Operation**: Since the result can be large, we will take results modulo \( 10^9 + 7 \).

### Implementation

Here's the complete Python program that implements the above logic:

```python
def digit_sum(n):
    MOD = 10**9 + 7
    total_sum = 0
    factor = 1  # This represents the current digit place (1, 10, 100, ...)
    
    while factor <= n:
        # Calculate the current digit place
        lower_numbers = n - (n // factor) * factor  # Numbers lower than the current digit place
        current_digit = (n // factor) % 10  # The current digit at the current place
        higher_numbers = n // (factor * 10)  # Numbers higher than the current digit place
        
        # Contribution from higher numbers
        total_sum += higher_numbers * factor * 45  # Each complete set contributes 0-9, which sums to 45
        total_sum %= MOD
        
        # Contribution from the current digit
        total_sum += current_digit * (current_digit - 1) // 2 * factor  # Sum of digits 0 to current_digit-1
        total_sum %= MOD
        
        # Contribution from the lower numbers
        total_sum += current_digit * (lower_numbers + 1)  # Current digit contributes to lower numbers
        total_sum %= MOD
        
        # Move to the next digit place
        factor *= 10
    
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

- **digit_sum(n)**: This function calculates the total digit sum from 1 to \( n \).
  - We loop through each digit place (units, tens, hundreds, etc.) until we exceed \( n \).
  - For each digit place, we calculate contributions from higher digits, the current digit, and lower digits.
  - We use modular arithmetic to keep the results manageable.

- **main()**: This function reads the input, calls the `digit_sum` function, and prints the result.

### Complexity:
The algorithm runs in \( O(\log_{10}(n)) \) time, which is efficient enough given the constraints (up to \( 10^{18} \)). Each iteration processes a single digit place, making it feasible for large values of \( n \).