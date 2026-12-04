To solve the problem of calculating the total sum of the decimal digits for all integers from 1 to n, where n can be as large as \(10^{18}\), we need an efficient approach. A direct computation by iterating through each number would be infeasible due to the size of n.

### Approach

1. **Digit Contribution Calculation**:
   We can break down the problem by analyzing how each digit contributes to the total sum of digits across all numbers from 1 to n. We will consider each digit position (units, tens, hundreds, etc.) separately.

2. **Counting Digit Contributions**:
   For each digit position, we can determine how many times each digit (0-9) appears in that position across all numbers from 1 to n. This involves:
   - Counting how many complete sets of 10 contribute to that digit position.
   - Handling the remaining numbers that do not complete a full set of 10.

3. **Modular Arithmetic**:
   Since the result needs to be computed modulo \(10^9 + 7\), we will ensure that all calculations respect this modulus to prevent overflow and maintain efficiency.

### Implementation

Here is the complete Python program that implements the above logic:

```python
def digit_sum(n):
    MOD = 10**9 + 7
    total_sum = 0
    factor = 1  # This represents the current digit position (1, 10, 100, ...)
    
    while factor <= n:
        lower_numbers = n - (n // factor) * factor  # Numbers lower than the current digit
        current_digit = (n // factor) % 10  # The current digit we are analyzing
        higher_numbers = n // (factor * 10)  # Numbers higher than the current digit
        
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

### Explanation of the Code

- **Function `digit_sum(n)`**:
  - This function calculates the total sum of digits for all numbers from 1 to n.
  - It iterates through each digit position using a `factor` that represents the current place value (units, tens, hundreds, etc.).
  - For each digit position, it calculates contributions from:
    - Higher digits (complete sets of 10).
    - The current digit itself.
    - Lower digits (the remainder of numbers that do not complete a full set).

- **Main Function**:
  - Reads input, calls the `digit_sum` function, and prints the result.

This approach efficiently computes the required sum without iterating through each number, making it feasible even for the upper limit of \(n = 10^{18}\).