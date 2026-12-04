To solve this problem, we need to compute the total number of coins Omar saves after `n` days, where the number of coins saved each day follows a geometric progression. The solution involves efficiently calculating the sum of a geometric series modulo `m` without directly computing large exponents, which could be computationally infeasible for large values of `a` and `n`.

### Approach
1. **Problem Analysis**: 
   - On day 1, Omar saves 1 coin.
   - On each subsequent day, he saves `a` times the number of coins he saved the previous day.
   - The total coins after `n` days is the sum of the geometric series: \(1 + a + a^2 + \ldots + a^{n-1}\).
   - The result must be printed modulo `m`.

2. **Key Insight**:
   - For \(a = 0\), the total coins after any number of days (≥1) is 1.
   - For \(a = 1\), the total coins is simply `n` (since each day he saves 1 coin).
   - For \(a > 1\), the sum of the geometric series can be computed using the formula: \(S = \frac{a^n - 1}{a - 1}\). However, directly computing \(a^n\) is impractical for large `n` (up to \(10^6\)) and large `a` (up to \(10^9\)).

3. **Efficient Calculation**:
   - To handle large values, we use modular arithmetic properties. Specifically, we compute \(a^n \mod (m \times (a - 1))\) to avoid large intermediate values.
   - The numerator \((a^n - 1)\) is adjusted to be non-negative modulo \(m \times (a - 1)\).
   - The division by \((a - 1)\) is performed as an integer division since \((a^n - 1)\) is divisible by \((a - 1)\).

4. **Algorithm Selection**:
   - Use Python's built-in `pow` function with three arguments for efficient modular exponentiation.
   - Handle edge cases for \(a = 0\) and \(a = 1\) separately.
   - For \(a > 1\), compute the result using the derived formula and modular arithmetic.

### Solution Code
```python
def main():
    a, n, m = map(int, input().split())
    if a == 0:
        print(1 % m)
    elif a == 1:
        print(n % m)
    else:
        d = a - 1
        mod_val = m * d
        an_mod = pow(a, n, mod_val)
        num = (an_mod - 1) % mod_val
        total = num // d
        total %= m
        print(total)

if __name__ == '__main__':
    main()
```

### Explanation
1. **Input Handling**: The program reads three integers `a`, `n`, and `m` from standard input.
2. **Edge Cases**:
   - If `a` is 0, the result is 1 (mod `m`), as all days after the first contribute 0 coins.
