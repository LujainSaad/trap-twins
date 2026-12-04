To solve the problem of calculating the total sum of the decimal digits for every integer from 1 to n, we need to consider the constraints, especially since n can be as large as \(10^{18}\). A direct approach that iterates through each number would be inefficient and infeasible.

Instead, we can use a mathematical approach to compute the digit sums more efficiently. The key idea is to break down the problem based on the contribution of each digit position (units, tens, hundreds, etc.) across all numbers from 1 to n.

Here’s a complete Python program that implements this approach:

```python
def digit_sum(n):
    MOD = 10**9 + 7
    total_sum = 0
    factor = 1  # This represents the current digit position (1, 10, 100, ...)
    
    while factor <= n:
        # Calculate the total number of complete sets of 0-9 in this digit position
        lower_numbers = n - (n // factor) * factor  # Numbers below the current digit
        current_digit = (n // factor) % 10  # The current digit we are examining
        higher_numbers = n // (factor * 10)  # Numbers above the current digit
        
        # Contribution from complete sets of 0-9
        total_sum += higher_numbers * (factor * 45) % MOD
        total_sum %= MOD
        
        # Contribution from the current digit
        total_sum += current_digit * (current_digit * (current_digit - 1) // 2 * factor) % MOD
        total_sum %= MOD
        
        # Contribution from the lower numbers
        total_sum += current_digit * (lower_numbers + 1) % MOD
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

1. **Function `digit_sum(n)`**:
   - This function calculates the total sum of the digits from 1 to n.
   - It initializes `total_sum` to accumulate the result and `factor` to represent the current digit position (1 for units, 10 for tens, etc.).
   - The loop continues until `factor` exceeds `n`.
   - For each digit position:
     - It calculates how many complete sets of digits (0-9) fit into the numbers from 1 to n.
     - It computes the contribution of the current digit and the lower numbers.
     - The contributions are added to `total_sum`, ensuring to take modulo \(10^9 + 7\) to prevent overflow.

2. **Function `main()`**:
   - This function reads the input, calls `digit_sum(n)`, and prints the result.

### Complexity:
The algorithm runs in \(O(\log_{10}(n))\) time, which is efficient enough given the constraints, as it processes each digit position separately.