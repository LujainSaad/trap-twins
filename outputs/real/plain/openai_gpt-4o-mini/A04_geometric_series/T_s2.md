Here's a complete Python 3 program that solves the problem of computing the power sum \( (a^0 + a^1 + a^2 + ... + a^{n-1}) \mod m \):

```python
def power_sum(a, n, m):
    if a == 0:
        return 1 if n > 0 else 0
    
    # Calculate the sum using the formula for the geometric series
    # S = a^0 + a^1 + ... + a^(n-1) = (1 - a^n) / (1 - a) if a != 1
    if a == 1:
        return n % m
    
    # Calculate a^n % m using modular exponentiation
    a_n = pow(a, n, m)
    
    # Calculate the sum modulo m
    # S = (1 - a^n) / (1 - a) mod m
    # We need to find the modular inverse of (1 - a) mod m
    numerator = (1 - a_n + m) % m
    denominator = (1 - a + m) % m
    
    # To find the modular inverse of denominator mod m
    def mod_inverse(x, mod):
        # Using Fermat's Little Theorem: x^(mod-2) is the modular inverse of x mod mod
        return pow(x, mod - 2, mod)
    
    denominator_inv = mod_inverse(denominator, m)
    
    # The result is (numerator * denominator_inv) % m
    result = (numerator * denominator_inv) % m
    return result

# Read input
a, n, m = map(int, input().strip().split())

# Compute the result
result = power_sum(a, n, m)

# Print the result
print(result)
```

### Explanation:
1. **Input Handling**: The program reads three integers \( a \), \( n \), and \( m \) from standard input.
2. **Special Cases**:
   - If \( a = 0 \), the sum is \( 1 \) if \( n > 0 \) (since \( 0^0 \) is defined as \( 1 \)).
   - If \( a = 1 \), the sum simplifies to \( n \) because \( 1^k = 1 \) for any \( k \).
3. **Geometric Series**: For \( a \neq 1 \), the sum can be computed using the formula for the geometric series:
   \[
   S = \frac{1 - a^n}{1 - a}
   \]
4. **Modular Arithmetic**:
   - The numerator is computed as \( (1 - a^n) \mod m \).
   - The denominator is computed as \( (1 - a) \mod m \).
   - The modular inverse of the denominator is calculated using Fermat's Little Theorem, which is efficient for large numbers.
5. **Final Calculation**: The result is computed as \( (numerator \times denominator\_inv) \mod m \) and printed.

This program efficiently handles the constraints provided, especially with \( n \) being as large as \( 10^{18} \).