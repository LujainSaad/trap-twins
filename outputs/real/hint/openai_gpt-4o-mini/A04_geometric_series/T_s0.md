To solve the problem of computing the sum \( S = a^0 + a^1 + a^2 + ... + a^{n-1} \) modulo \( m \), we can leverage the formula for the sum of a geometric series. The sum can be expressed as:

\[
S = \frac{a^n - 1}{a - 1} \quad \text{if } a \neq 1
\]

For the case where \( a = 1 \), the sum simplifies to \( S = n \).

Given the constraints where \( n \) can be as large as \( 10^{18} \), we need to compute \( a^n \) efficiently using modular exponentiation. Additionally, we need to handle the division by \( a - 1 \) in a modular context, which requires finding the modular inverse.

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

def modular_inverse(a, m):
    # Using Fermat's Little Theorem to find a^(m-2) mod m
    return modular_exponentiation(a, m - 2, m)

def power_sum(a, n, m):
    if a == 1:
        return n % m
    else:
        a_n = modular_exponentiation(a, n, m)
        numerator = (a_n - 1 + m) % m  # a^n - 1 mod m
        denominator = (a - 1 + m) % m  # a - 1 mod m
        denominator_inv = modular_inverse(denominator, m)
        result = (numerator * denominator_inv) % m
        return result

if __name__ == "__main__":
    import sys
    input_data = sys.stdin.read().strip()
    a, n, m = map(int, input_data.split())
    result = power_sum(a, n, m)
    print(result)
```

### Explanation of the Code:
1. **modular_exponentiation**: This function computes \( base^{exp} \mod mod \) using the method of exponentiation by squaring, which is efficient for large exponents.
  
2. **modular_inverse**: This function computes the modular inverse using Fermat's Little Theorem, which states that if \( m \) is prime, then \( a^{m-1} \equiv 1 \mod m \). Thus, \( a^{m-2} \equiv a^{-1} \mod m \).

3. **power_sum**: This function calculates the sum based on the value of \( a \):
   - If \( a = 1 \), it simply returns \( n \mod m \).
   - If \( a \neq 1 \), it computes \( a^n \mod m \), calculates the numerator and denominator, finds the modular inverse of the denominator, and finally computes the result.

4. **Main block**: Reads input, processes it, and prints the result.

This program efficiently handles the constraints provided and computes the desired sum modulo \( m \).