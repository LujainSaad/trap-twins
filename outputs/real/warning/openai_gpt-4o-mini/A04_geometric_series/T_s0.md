To solve the problem of computing the sum \( S = a^0 + a^1 + a^2 + ... + a^{n-1} \) modulo \( m \), we can leverage the formula for the sum of a geometric series. The sum can be expressed as:

\[
S = \frac{a^n - 1}{a - 1} \quad \text{(if } a \neq 1\text{)}
\]

For the case where \( a = 1 \), the sum simplifies to \( S = n \).

Given the constraints, especially with \( n \) being as large as \( 10^{18} \), we need to compute powers efficiently using modular arithmetic. Python's built-in `pow` function allows us to compute powers with a modulus efficiently using exponentiation by squaring.

Here's the complete Python program that implements this logic:

```python
def power_sum(a, n, m):
    if a == 0:
        return 1 if n > 0 else 0  # a^0 = 1, a^k = 0 for k > 0
    if a == 1:
        return n % m  # 1^0 + 1^1 + ... + 1^(n-1) = n
    # Calculate a^n % m
    a_n = pow(a, n, m)
    # Calculate (a^n - 1) % m
    numerator = (a_n - 1 + m) % m
    # Calculate (a - 1) % m
    denominator = (a - 1) % m
    # Use modular inverse to compute the result
    # We need to find the modular inverse of (a - 1) mod m
    # Using Fermat's Little Theorem since m is prime
    inverse_denominator = pow(denominator, m - 2, m)
    result = (numerator * inverse_denominator) % m
    return result

# Read input
import sys
input = sys.stdin.read
a, n, m = map(int, input().strip().split())

# Calculate the result
result = power_sum(a, n, m)

# Print the result
print(result)
```

### Explanation of the Code:
1. **Input Handling**: The program reads a single line of input containing three integers \( a \), \( n \), and \( m \).
2. **Special Cases**:
   - If \( a = 0 \), the sum is \( 1 \) if \( n > 0 \) (since \( a^0 = 1 \)), otherwise \( 0 \).
   - If \( a = 1 \), the sum is simply \( n \) because all terms are \( 1 \).
3. **Geometric Series Calculation**:
   - For \( a > 1 \), we compute \( a^n \mod m \) using `pow(a, n, m)`.
   - The numerator \( (a^n - 1) \mod m \) is calculated.
   - The denominator \( (a - 1) \mod m \) is computed.
4. **Modular Inverse**: We find the modular inverse of the denominator using Fermat's Little Theorem, which is applicable since \( m \) is assumed to be prime.
5. **Final Result**: The result is computed as \( (numerator \times inverse\_denominator) \mod m \) and printed.

This approach efficiently handles the large constraints provided in the problem statement.