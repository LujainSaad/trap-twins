
To solve this problem, we need to calculate the total number of coins Omar saves over `n` days, where the number of coins saved each day follows a geometric progression. The first day he saves 1 coin, the second day he saves `a` coins, the third day `a^2` coins, and so on, up to the `n`-th day where he saves `a^(n-1)` coins. The result should be printed modulo `m`.

### Approach
1. **Special Cases Handling**:
   - **Case 1 (a = 0)**: Regardless of `n` (as long as `n >= 1`), the total coins saved will be 1 because after the first day, all subsequent days contribute 0 coins. Thus, the result is `1 % m`.
   - **Case 2 (a = 1)**: Each day Omar saves exactly 1 coin. Therefore, the total coins saved over `n` days is `n`, so the result is `n % m`.

2. **General Case (a >= 2)**:
   - **Geometric Series Sum**: The total coins saved is the sum of a geometric series: \( S = 1 + a + a^2 + \ldots + a^{n-1} \). This sum can be computed using the formula \( S = \frac{a^n - 1}{a - 1} \).
   - **Modulo Handling**: To compute \( S \mod m \), we use modular arithmetic properties. Specifically:
     - Compute \( a^n \mod (m \times (a - 1)) \) using Python's built-in `pow` function with three arguments for efficient computation.
     - Let \( x = a^n \mod (m \times (a - 1)) \). Then, \( k = (x - 1) \mod (m \times (a - 1)) \).
     - The result is obtained by integer division of `k` by `(a - 1)`, i.e., `k // (a - 1)`. This works because \( a^n - 1 \) is divisible by \( a - 1 \), and the division is exact in integers.

### Solution Code
```python
def main():
    import sys
    a, n, m = map(int, sys.stdin.readline().split())
    if a == 0:
        print(1 % m)
    elif a == 1:
        print(n % m)
    else:
        d = a - 1
        modulus = m * d
        x = pow(a, n, modulus)
        k = (x - 1) % modulus
        print(k // d)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input consists of three integers `a`, `n`, and `m` which represent the growth factor, the number of days, and the modulo value respectively.
2. **Handling Special Cases**:
   - **a = 0**: The total coins saved is always 1 (since only the first day contributes a coin). The result is `1 % m`.
   - **a = 1**: Each day contributes 1 coin, so the total is `n` coins. The result is `n % m`.
3. **General Case**:
   - **Modulus Calculation**: The modulus for the exponentiation is set to `m * (a - 1)` to handle the division by `(a - 1)` correctly.
   - **Exponentiation**: Compute \( a^n \mod \text{modulus} \) efficiently using Python's `pow` function.
   - **Adjustment and Division**: Compute `k` as `(x - 1) % modulus` to ensure it is non-negative. The result is then obtained by integer division of `k` by `(a - 1)`, which gives the exact quotient due to the properties of geometric series and modular arithmetic.
4. **Output**: The result is printed, which is the total coins saved modulo `m`.

This approach efficiently handles the geometric series sum using modular arithmetic and special case optimizations to ensure correctness and performance even for large values of `a`, `n`, and `m`.