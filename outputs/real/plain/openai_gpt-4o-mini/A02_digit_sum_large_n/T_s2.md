To solve the problem of calculating the total sum of the decimal digits for every integer from 1 to n, we need to consider the constraints, especially since n can be as large as \(10^{18}\). A direct approach that iterates through each number would be inefficient and infeasible due to time complexity. Instead, we can use a mathematical approach to compute the digit sums more efficiently.

The key idea is to break down the problem into manageable parts by analyzing the contribution of each digit position (units, tens, hundreds, etc.) across all numbers from 1 to n. We can calculate how many times each digit contributes to the total sum based on its position.

Here’s a complete Python program that implements this approach:

```python
def digit_sum(n):
    MOD = 10**9 + 7
    total_sum = 0
    factor = 1  # This will represent the current digit position (1, 10, 100, ...)
    
    while factor <= n:
        # Calculate the current digit's contribution
        lower_numbers = n - (n // factor) * factor  # Numbers lower than the current digit
        current_digit = (n // factor) % 10  # Current digit at the current position
        higher_numbers = n // (factor * 10)  # Numbers higher than the current digit
        
        # Contribution from higher numbers
        total_sum += higher_numbers * factor * 45  # Each digit contributes 0-9, sum is 45
        total_sum %= MOD
        
        # Contribution from the current digit
        total_sum += current_digit * (current_digit - 1) // 2 * factor  # Sum of digits 0 to current_digit-1
        total_sum %= MOD
        
        # Contribution from lower numbers
        total_sum += current_digit * (lower_numbers + 1)  # Current digit contributes to lower numbers
        total_sum %= MOD
        
        # Move to the next digit position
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
1. **Function `digit_sum(n)`**: This function calculates the total digit sum for all integers from 1 to n.
   - We loop through each digit position (units, tens, hundreds, etc.) using a `factor` that starts at 1 and multiplies by 10 in each iteration.
   - For each digit position, we calculate:
     - `lower_numbers`: The part of the number that is less than the current digit position.
     - `current_digit`: The digit at the current position.
     - `higher_numbers`: The part of the number that is greater than the current digit position.
   - We compute contributions from higher numbers, the current digit, and lower numbers, accumulating the results modulo \(10^9 + 7\).

2. **Function `main()`**: This function handles input and output. It reads the integer n from standard input, calls `digit_sum(n)`, and prints the result.

### Complexity:
The algorithm runs in \(O(\log_{10}(n))\) time, which is efficient enough given the constraints. Each iteration processes a single digit of n, making it feasible for very large values of n.