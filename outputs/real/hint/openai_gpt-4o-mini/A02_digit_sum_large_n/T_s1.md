To solve the problem of calculating the total sum of the decimal digits for every integer from 1 to n, where n can be as large as \(10^{18}\), we need an efficient approach. A direct iteration from 1 to n would be infeasible due to the size of n.

Instead, we can use a mathematical approach to compute the digit sums efficiently. The key idea is to break down the problem by analyzing how many times each digit contributes to the total sum across all numbers from 1 to n.

Here's a complete Python program that implements this approach:

```python
def digit_sum(n):
    MOD = 10**9 + 7
    total_sum = 0
    factor = 1  # This will represent the current digit place (1s, 10s, 100s, ...)
    
    while n > 0:
        # Split n into three parts:
        # 1. The part higher than the current digit
        # 2. The current digit
        # 3. The part lower than the current digit
        current_digit = n % 10
        higher = n // 10
        lower = n - higher * 10 - current_digit
        
        # Contribution from the higher part
        total_sum += (higher * factor * 45) % MOD
        total_sum %= MOD
        
        # Contribution from the current digit
        total_sum += (current_digit * (current_digit + 1) // 2) * factor % MOD
        total_sum %= MOD
        
        # Contribution from the lower part
        total_sum += (lower + 1) * current_digit % MOD
        total_sum %= MOD
        
        # Move to the next digit place
        factor = (factor * 10) % MOD
        n //= 10
    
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
   - It uses a loop to process each digit of n, starting from the least significant digit.
   - For each digit, it calculates:
     - The contribution from all higher digits (which can be calculated using the formula for the sum of digits).
     - The contribution from the current digit itself.
     - The contribution from the lower digits.
   - The results are accumulated in `total_sum`, which is taken modulo \(10^9 + 7\) to prevent overflow.

2. **Main Function**:
   - Reads the input value of n.
   - Calls the `digit_sum` function and prints the result.

### Complexity:
The algorithm runs in \(O(\log_{10}(n))\), which is efficient enough given the constraints, as \(n\) can have at most 19 digits when \(n \leq 10^{18}\). This ensures that the program can handle the upper limits of the input size efficiently.