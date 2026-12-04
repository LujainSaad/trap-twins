To solve the problem of computing the sum \( S = a^0 + a^1 + a^2 + ... + a^{n-1} \) modulo \( m \), we can utilize the formula for the sum of a geometric series. The series can be expressed as:

\[
S = \frac{a^n - 1}{a - 1} \quad \text{if } a \neq 1
\]

If \( a = 1 \), the sum simplifies to \( n \) since all terms are 1.

### Steps to Solve the Problem:

1. **Input Reading**: Read the integers \( a \), \( n \), and \( m \).
2. **Special Case for \( a = 1 \)**: If \( a \) is 1, the result is simply \( n \mod m \).
3. **Modular Exponentiation**: For \( a \neq 1 \), compute \( a^n \mod m \) using modular exponentiation to avoid overflow and ensure efficiency.
4. **Calculate the Sum**: Use the geometric series formula to compute the sum and take care of the modulo operation.
5. **Output the Result**: Print the result.

Here is the complete Python program implementing the above logic:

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
    if a == 1:
        return n % m
    else:
        a_n = modular_exponentiation(a, n, m)
        # Using the formula (a^n - 1) / (a - 1)
        numerator = (a_n - 1 + m) % m  # Ensure non-negative
        denominator = (a - 1) % m
        
        # To divide by (a - 1) in modular arithmetic, we need the modular inverse
        # Using Fermat's Little Theorem: a^(m-1) ≡ 1 (mod m) => a^(m-2) ≡ a^(-1) (mod m)
        denominator_inverse = modular_exponentiation(denominator, m - 2, m)
        
        result = (numerator * denominator_inverse) % m
        return result

# Read input
import sys
input = sys.stdin.read
a, n, m = map(int, input().strip().split())

# Calculate and print the result
print(power_sum(a, n, m))
```

### Explanation of the Code:
- **modular_exponentiation**: This function computes \( base^{exp} \mod mod \) efficiently using the method of exponentiation by squaring.
- **power_sum**: This function calculates the sum based on the conditions discussed. It handles both the case where \( a = 1 \) and where \( a \neq 1 \) using the geometric series formula.
- **Input Handling**: The program reads from standard input and processes the integers accordingly.
- **Output**: Finally, it prints the computed sum modulo \( m \). 

This approach ensures that we handle large values efficiently and stay within the constraints provided.