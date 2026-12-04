To solve the problem of computing the sum \( S = a^0 + a^1 + a^2 + ... + a^{n-1} \) modulo \( m \), we can utilize the formula for the sum of a geometric series. The sum can be expressed as:

\[
S = \frac{a^n - 1}{a - 1} \quad \text{if } a \neq 1
\]

If \( a = 1 \), the sum simplifies to \( S = n \) since every term in the series is 1.

### Steps to Solve the Problem:
1. **Handle the case when \( a = 1 \)**: If \( a = 1 \), the result is simply \( n \mod m \).
2. **Handle the case when \( a \neq 1 \)**: Use the geometric series formula. We need to compute \( a^n \mod m \) efficiently, which can be done using modular exponentiation.
3. **Compute the result using the formula**: After computing \( a^n \mod m \), we can calculate the sum using the formula and apply modulo \( m \) to the result.

### Implementation:
We'll implement the above logic in Python. Here's the complete program:

```python
def modular_exponentiation(base, exp, mod):
    result = 1
    base = base % mod
    while exp > 0:
        if (exp % 2) == 1:  # If exp is odd, multiply base with result
            result = (result * base) % mod
        exp = exp >> 1  # Divide exp by 2
        base = (base * base) % mod  # Square the base
    return result

def power_sum(a, n, m):
    if a == 1:
        return n % m
    else:
        a_n = modular_exponentiation(a, n, m)
        # S = (a^n - 1) / (a - 1)
        numerator = (a_n - 1 + m) % m  # a^n - 1 mod m
        denominator = (a - 1) % m
        
        # We need to find the modular inverse of denominator mod m
        # Using Fermat's Little Theorem since m is prime
        denominator_inv = modular_exponentiation(denominator, m - 2, m)
        
        result = (numerator * denominator_inv) % m
        return result

# Read input
import sys
input = sys.stdin.read
data = input().strip().split()
a = int(data[0])
n = int(data[1])
m = int(data[2])

# Calculate the result
result = power_sum(a, n, m)

# Print the result
print(result)
```

### Explanation of the Code:
- **modular_exponentiation**: This function computes \( base^{exp} \mod mod \) using the method of exponentiation by squaring, which is efficient for large exponents.
- **power_sum**: This function calculates the sum based on the conditions discussed. It handles both cases (when \( a = 1 \) and \( a \neq 1 \)).
- **Input Handling**: The program reads input directly from standard input, splits it into the three integers \( a \), \( n \), and \( m \), and then computes the result using the `power_sum` function.

This approach efficiently handles the constraints provided, especially the large values for \( n \) (up to \( 10^{18} \)).