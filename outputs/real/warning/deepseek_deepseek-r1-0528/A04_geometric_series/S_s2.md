To solve this problem, we need to compute the total number of coins Omar saves over `n` days, where the number of coins saved each day follows a geometric progression. The first day he saves 1 coin, the second day he saves `a` coins, the third day `a^2` coins, and so on. The solution involves calculating the sum of this geometric series modulo `m` efficiently, especially given the constraints where `a`, `n`, and `m` can be very large.

### Approach
1. **Special Cases Handling**:
   - **Case 1 (a = 0)**: Regardless of `n` (as long as `n >= 1`), the total coins saved will be 1 (since all subsequent days after the first day contribute 0 coins). Thus, the result is `1 % m`.
   - **Case 2 (a = 1)**: Each day Omar saves exactly 1 coin. The total over `n` days is `n`, so the result is `n % m`.

2. **General Case (a >= 2)**:
   - **Geometric Series Sum**: The sum of the series `1 + a + a^2 + ... + a^(n-1)` can be expressed as `(a^n - 1) / (a - 1)`. However, directly computing `a^n` is infeasible for large `a` and `n`.
   - **Modular Arithmetic**: To handle large numbers, we compute the result modulo `m` using properties of modular arithmetic. Specifically:
     - Let `D = a - 1` and `M = D * m`.
     - Compute `a^n mod M` using Python's built-in `pow` function with three arguments for efficient modular exponentiation.
     - The numerator `(a^n - 1)` modulo `M` is then `(total_mod - 1) % M`, ensuring it is non-negative.
     - Since `(a^n - 1)` is divisible by `D`, the result is obtained by integer division of the numerator by `D`, i.e., `(a^n - 1) // D mod m = (numerator // D)`. This value is the required result.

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
        D = a - 1
        M = D * m
        total_mod = pow(a, n, M)
        r = (total_mod - 1) % M
        result = r // D
        print(result)

if __name__ == "__main__":
    main()
```

### Explanation
1. **Reading Input**: The input consists of three integers `a`, `n`, and `m`.
2. **Handling Special Cases**:
   - **a = 0**: The total coins saved is always 1, so output `1 % m`.
   - **a = 1**: Each day contributes 1 coin, so the total is `n`, output `n % m`.
3. **General Case (a >= 2)**:
   - **Compute D and M**: `D` is `a - 1` and `M` is `D * m`.
   - **Modular Exponentiation**: Compute `a^n mod M` efficiently using `pow(a, n, M)`.
   - **Residue Calculation**: Compute `(a^n - 1) mod M` as `(total_mod - 1) % M`, ensuring it is non-negative.
   - **Result Calculation**: The result is obtained by integer division of the residue by `D`, which directly gives the sum of the geometric series modulo `m`.
4. **Output**: The computed result is printed.

This approach efficiently handles the large constraints by leveraging modular arithmetic and properties of geometric series, ensuring optimal performance even for the upper limits of the input sizes.