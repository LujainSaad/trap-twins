To solve the problem of computing the sum \( S = a^0 + a^1 + a^2 + ... + a^{n-1} \) modulo \( m \), we can utilize the formula for the sum of a geometric series. The series can be expressed as:

\[
S = \frac{a^n - 1}{a - 1} \quad \text{if } a \neq 1
\]

If \( a = 1 \), the sum simplifies to \( S = n \) since every term in the series is 1.

Given the constraints:
- \( 0 \leq a \leq 10^9 \)
- \( 1 \leq n \leq 10^6 \)
- \( 1 \leq m \leq 10^9 \)

We need to compute \( S \) modulo \( m \). 

### Steps:
1. If \( a = 0 \):
   - If \( n > 0 \), \( S = 1 \) (since \( a^0 = 1 \)).
2. If \( a = 1 \):
   - \( S = n \mod m \).
3. If \( a > 1 \):
   - Compute \( a^n \mod m \) using modular exponentiation.
   - Use the formula for the geometric series and compute the result modulo \( m \).

### Implementation:
We will implement the above logic in Python, using the built-in `pow` function for efficient modular exponentiation.

Here is the complete Python program:

```python
def power_sum(a, n, m):
    if a == 0:
        return 1  # Since a^0 = 1
    elif a == 1:
        return n % m  # Since 1^k = 1 for any k
    else:
        # Calculate a^n % m
        a_n = pow(a, n, m)
        # Calculate the sum using the geometric series formula
        # S = (a^n - 1) / (a - 1) mod m
        numerator = (a_n - 1 + m) % m  # (a^n - 1) % m
        denominator = (a - 1) % m
        
        # To divide by (a - 1) in modular arithmetic, we need the modular inverse
        # Using Fermat's Little Theorem: a^(m-1) ≡ 1 (mod m) => a^(m-2) ≡ a^(-1) (mod m)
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
- We define a function `power_sum` that takes three parameters: \( a \), \( n \), and \( m \).
- Depending on the value of \( a \), we handle the cases for \( a = 0 \), \( a = 1 \), and \( a > 1 \) separately.
- For \( a > 1 \), we compute \( a^n \mod m \) using `pow(a, n, m)`, which efficiently computes the power with modulus.
- We calculate the numerator and denominator for the geometric series formula and find the modular inverse of the denominator using Fermat's theorem.
- Finally, we compute the result and print it. 

This approach ensures that we handle large numbers efficiently and stay within the constraints provided.