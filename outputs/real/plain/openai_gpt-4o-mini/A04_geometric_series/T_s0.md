Here's a complete Python 3 program that solves the problem of computing the power sum \( S = a^0 + a^1 + a^2 + ... + a^{(n-1)} \) modulo \( m \):

```python
def power_sum(a, n, m):
    if n == 0:
        return 0
    if a == 0:
        return 1 % m  # Since a^0 = 1 and all other terms are 0
    
    # Using the formula for the sum of a geometric series
    # S = a^0 + a^1 + ... + a^(n-1) = (1 - a^n) / (1 - a) if a != 1
    if a == 1:
        return n % m  # If a is 1, the sum is simply n (1 + 1 + ... + 1, n times)
    
    # Calculate a^n % m
    a_n = pow(a, n, m)
    
    # Calculate the sum using the geometric series formula
    # S = (1 - a^n) / (1 - a) mod m
    numerator = (1 - a_n + m) % m  # (1 - a^n) % m
    denominator = (1 - a + m) % m   # (1 - a) % m
    
    # We need to find the modular inverse of the denominator
    # Using Fermat's Little Theorem: a^(p-1) ≡ 1 (mod p) => a^(p-2) ≡ a^(-1) (mod p)
    # Here, m is prime, so we can use this theorem
    def mod_inverse(x, mod):
        return pow(x, mod - 2, mod)
    
    denominator_inv = mod_inverse(denominator, m)
    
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

### Explanation:
1. **Input Handling**: The program reads three integers `a`, `n`, and `m` from standard input.
2. **Special Cases**:
   - If `n` is 0, the sum is 0.
   - If `a` is 0, the only non-zero term is \( a^0 \), which is 1.
   - If `a` is 1, the sum is simply `n` since all terms are 1.
3. **Geometric Series**: For other values of `a`, we use the formula for the sum of a geometric series:
   \[
   S = \frac{1 - a^n}{1 - a} \mod m
   \]
4. **Modular Arithmetic**: We compute \( a^n \mod m \) using Python's built-in `pow` function, which efficiently computes powers with modulus.
5. **Modular Inverse**: To divide in modular arithmetic, we compute the modular inverse of the denominator using Fermat's Little Theorem.
6. **Final Calculation**: The result is computed and printed.

This program efficiently handles the constraints provided, especially with large values of `n` up to \( 10^{18} \).