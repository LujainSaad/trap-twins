To solve the problem of calculating the sum \( S = a^0 + a^1 + a^2 + ... + a^{n-1} \) modulo \( m \), we can utilize the formula for the sum of a geometric series. The sum can be expressed as:

\[
S = \frac{a^n - 1}{a - 1} \quad \text{if } a \neq 1
\]

If \( a = 1 \), the sum simplifies to \( S = n \) since every term in the series is 1.

Given the constraints:
- \( 0 \leq a \leq 10^9 \)
- \( 1 \leq n \leq 10^6 \)
- \( 1 \leq m \leq 10^9 \)

We need to handle large numbers carefully, especially when calculating powers and performing divisions. Python's built-in `pow` function allows us to compute powers with a modulus efficiently, and we can also use the modular multiplicative inverse to handle divisions in modular arithmetic.

Here's the complete Python program to solve the problem:

```python
def power_sum(a, n, m):
    if a == 0:
        return 1 % m  # a^0 = 1
    if a == 1:
        return n % m  # a^0 + a^1 + ... + a^(n-1) = n when a = 1
    
    # Calculate a^n % m
    a_n = pow(a, n, m)
    
    # Calculate (a^n - 1) % m
    numerator = (a_n - 1 + m) % m
    
    # Calculate (a - 1) % m
    denominator = (a - 1) % m
    
    # Calculate the modular inverse of (a - 1) % m
    # Using Fermat's Little Theorem since m is prime
    denominator_inv = pow(denominator, m - 2, m)
    
    # Final result
    result = (numerator * denominator_inv) % m
    return result

# Read input
import sys
input = sys.stdin.read
a, n, m = map(int, input().strip().split())

# Calculate and print the result
print(power_sum(a, n, m))
```

### Explanation of the Code:
1. **Input Handling**: The program reads a single line of input containing three integers \( a \), \( n \), and \( m \).
2. **Special Cases**:
   - If \( a = 0 \), the sum is simply \( 1 \) (since \( a^0 = 1 \)).
   - If \( a = 1 \), the sum is \( n \) (since all terms are \( 1 \)).
3. **Geometric Series Calculation**:
   - For \( a \neq 0 \) and \( a \neq 1 \), we calculate \( a^n \mod m \) using `pow`.
   - We compute the numerator \( (a^n - 1) \mod m \).
   - We compute the denominator \( (a - 1) \mod m \).
4. **Modular Inverse**: We find the modular inverse of the denominator using Fermat's Little Theorem, which is efficient for large numbers.
5. **Final Calculation**: The result is computed using the formula for the geometric series and printed.

This approach is efficient and works well within the given constraints.