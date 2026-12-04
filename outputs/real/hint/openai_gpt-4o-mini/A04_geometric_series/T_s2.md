To solve the problem of computing the sum \( S = a^0 + a^1 + a^2 + ... + a^{n-1} \) modulo \( m \), we can leverage the formula for the sum of a geometric series. The sum can be computed efficiently even for large \( n \) (up to \( 10^{18} \)).

The geometric series sum can be expressed as:
- If \( a = 1 \): \( S = n \) (since every term is 1).
- If \( a \neq 1 \): 
  \[
  S = \frac{a^n - 1}{a - 1}
  \]

Given that \( n \) can be extremely large, we need to compute \( a^n \mod m \) efficiently using modular exponentiation.

Here's the complete Python program that implements this logic:

```python
def modular_exponentiation(base, exp, mod):
    result = 1
    base = base % mod
    while exp > 0:
        if (exp % 2) == 1:  # If exp is odd
            result = (result * base) % mod
        exp = exp >> 1  # Divide exp by 2
        base = (base * base) % mod  # Square the base
    return result

def power_sum(a, n, m):
    if a == 0:
        return 0 if n > 0 else 1  # 0^0 is conventionally 1, but since n >= 1, we return 0
    if a == 1:
        return n % m  # 1^0 + 1^1 + ... + 1^(n-1) = n
    # Calculate a^n % m
    a_n_mod = modular_exponentiation(a, n, m)
    # Calculate the sum using the formula
    # S = (a^n - 1) / (a - 1) % m
    numerator = (a_n_mod - 1 + m) % m  # a^n - 1
    denominator = (a - 1) % m  # a - 1
    # We need to find the modular inverse of denominator mod m
    # Using Fermat's little theorem since m is prime
    if denominator == 0:
        return numerator  # This case happens when a = 1
    denominator_inv = modular_exponentiation(denominator, m - 2, m)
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
1. **Modular Exponentiation**: The `modular_exponentiation` function computes \( base^{exp} \mod mod \) using the method of exponentiation by squaring, which is efficient for large exponents.
  
2. **Power Sum Calculation**: The `power_sum` function handles the special cases for \( a = 0 \) and \( a = 1 \). For other values of \( a \), it computes \( a^n \mod m \) and then calculates the sum using the geometric series formula. It also computes the modular inverse of \( a - 1 \) using Fermat's theorem, which is applicable since \( m \) is assumed to be prime.

3. **Input Handling**: The program reads input directly from standard input, which is suitable for competitive programming environments.

This program efficiently computes the required sum even for the upper limits of the input constraints.