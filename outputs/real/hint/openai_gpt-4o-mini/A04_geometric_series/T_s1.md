To solve the problem of computing the sum \( S = a^0 + a^1 + a^2 + ... + a^{n-1} \) modulo \( m \), we can utilize the formula for the sum of a geometric series. The sum can be computed efficiently even for very large \( n \) (up to \( 10^{18} \)).

The formula for the sum of the first \( n \) terms of a geometric series is:

\[
S = \frac{a^n - 1}{a - 1}
\]

if \( a \neq 1 \). If \( a = 1 \), the sum simplifies to \( n \).

Given the constraints, we need to ensure that our calculations are performed modulo \( m \). Here's how we can implement this in Python:

1. If \( a = 0 \), the sum is simply \( 1 \) if \( n > 0 \) (since \( 0^0 \) is defined as \( 1 \)).
2. If \( a = 1 \), the sum is \( n \) modulo \( m \).
3. For \( a > 1 \), we compute \( a^n \mod m \) using modular exponentiation, and then apply the geometric series formula.

Here's the complete Python program:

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
        return 1  # 0^0 is defined as 1
    elif a == 1:
        return n % m  # Sum is n when a is 1
    else:
        # Calculate a^n % m
        a_n_mod_m = modular_exponentiation(a, n, m)
        # Calculate (a^n - 1) % m
        numerator = (a_n_mod_m - 1 + m) % m
        # Calculate (a - 1) % m
        denominator = (a - 1) % m
        
        # We need to find the modular inverse of denominator mod m
        # Using Fermat's Little Theorem since m is prime
        denominator_inv = modular_exponentiation(denominator, m - 2, m)
        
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
- **modular_exponentiation**: This function computes \( base^{exp} \mod mod \) using the method of exponentiation by squaring, which is efficient and works in \( O(\log(exp)) \) time.
- **power_sum**: This function handles the different cases based on the value of \( a \) and computes the sum using the geometric series formula when applicable.
- The program reads input values, processes them, and prints the result.

This approach ensures that we can handle the maximum constraints efficiently.