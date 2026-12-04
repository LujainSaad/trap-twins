To solve the problem of computing the sum \( S = a^0 + a^1 + a^2 + ... + a^{n-1} \) modulo \( m \), we can utilize the formula for the sum of a geometric series. The sum can be expressed as:

\[
S = \frac{a^n - 1}{a - 1} \quad \text{if } a \neq 1
\]

If \( a = 1 \), then the sum simplifies to \( S = n \) since every term in the series is 1.

Given the constraints:
- \( 0 \leq a \leq 10^9 \)
- \( 1 \leq n \leq 10^{18} \)
- \( 1 \leq m \leq 10^9 \)

We need to handle large values of \( n \) efficiently. The key steps are:
1. Use modular exponentiation to compute \( a^n \mod m \).
2. Use modular arithmetic to compute the sum \( S \) while avoiding division directly, which can be tricky in modular arithmetic.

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
        return 0 if n > 0 else 1  # 0^0 is typically defined as 1
    if a == 1:
        return n % m  # 1^0 + 1^1 + ... + 1^(n-1) = n
    # Calculate a^n % m
    a_n = modular_exponentiation(a, n, m)
    # Calculate (a^n - 1) % m
    numerator = (a_n - 1 + m) % m  # Ensure non-negative
    # Calculate (a - 1) % m
    denominator = (a - 1) % m
    
    # We need to find the modular inverse of (a - 1) mod m
    # Using Fermat's Little Theorem since m is prime
    # a^(m-1) ≡ 1 (mod m) => a^(m-2) ≡ a^(-1) (mod m)
    def modular_inverse(x, mod):
        return modular_exponentiation(x, mod - 2, mod)
    
    denominator_inv = modular_inverse(denominator, m)
    
    # S = (numerator * denominator_inv) % m
    S = (numerator * denominator_inv) % m
    return S

# Read input
import sys
input = sys.stdin.read
a, n, m = map(int, input().strip().split())

# Compute the result
result = power_sum(a, n, m)

# Print the result
print(result)
```

### Explanation:
1. **Modular Exponentiation**: The function `modular_exponentiation` computes \( a^n \mod m \) efficiently using the method of exponentiation by squaring.
2. **Power Sum Calculation**: The function `power_sum` handles the cases for \( a = 0 \) and \( a = 1 \) separately. For other values of \( a \), it computes the sum using the geometric series formula.
3. **Modular Inverse**: We compute the modular inverse of \( a - 1 \) using Fermat's Little Theorem, which is applicable since \( m \) is guaranteed to be at least 1.
4. **Input and Output**: The program reads input from standard input and prints the result.

This approach ensures that we can handle the large constraints efficiently without running into performance issues.