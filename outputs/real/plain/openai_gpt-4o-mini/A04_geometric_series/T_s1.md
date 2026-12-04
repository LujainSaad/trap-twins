Here's a complete Python 3 program that solves the problem of computing the power sum modulo `m`. The program reads three integers `a`, `n`, and `m` from standard input and calculates the sum \( S = a^0 + a^1 + a^2 + ... + a^{(n-1)} \mod m \).

To handle the potentially large value of `n` (up to \( 10^{18} \)), we can use the formula for the sum of a geometric series. The sum can be computed efficiently using modular arithmetic.

Here's the implementation:

```python
def modular_exponentiation(base, exp, mod):
    result = 1
    base = base % mod
    while exp > 0:
        if (exp % 2) == 1:  # If exp is odd
            result = (result * base) % mod
        exp = exp >> 1  # Divide exp by 2
        base = (base * base) % mod
    return result

def power_sum(a, n, m):
    if a == 1:
        # If a is 1, the sum is simply n % m
        return n % m
    else:
        # Calculate the sum using the formula for geometric series
        # S = a^0 + a^1 + ... + a^(n-1) = (a^n - 1) / (a - 1)
        a_n = modular_exponentiation(a, n, m)  # a^n % m
        sum_mod = (a_n - 1 + m) % m  # a^n - 1
        denominator = (a - 1) % m
        
        # We need to find the modular inverse of (a - 1) mod m
        # Using Fermat's Little Theorem since m is prime
        denominator_inv = modular_exponentiation(denominator, m - 2, m)
        
        # Final result
        result = (sum_mod * denominator_inv) % m
        return result

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    a, n, m = map(int, input().strip().split())
    print(power_sum(a, n, m))
```

### Explanation:
1. **Modular Exponentiation**: The function `modular_exponentiation` computes \( base^{exp} \mod mod \) efficiently using the method of exponentiation by squaring.
  
2. **Power Sum Calculation**:
   - If \( a = 1 \), the sum simplifies to \( n \mod m \).
   - For \( a > 1 \), we compute \( a^n \mod m \) and use the geometric series formula to find the sum.
   - The sum is calculated as \( (a^n - 1) / (a - 1) \). To perform this division in modular arithmetic, we need the modular inverse of \( (a - 1) \mod m \), which is computed using Fermat's Little Theorem.

3. **Input Handling**: The program reads input directly from standard input, which is suitable for competitive programming environments.

This program efficiently handles the constraints provided in the problem statement.