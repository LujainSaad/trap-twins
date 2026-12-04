To solve the problem of calculating the total number of coins Omar saves over `n` days, where he saves `1` coin on the first day and `a` times as many coins on each subsequent day, we can break down the problem as follows:

1. **Understanding the Coin Savings**:
   - On day 1, he saves `1` coin.
   - On day 2, he saves `a` coins.
   - On day 3, he saves `a^2` coins.
   - On day 4, he saves `a^3` coins.
   - ...
   - On day `n`, he saves `a^(n-1)` coins.

   The total number of coins saved after `n` days can be expressed as:
   \[
   \text{Total coins} = 1 + a + a^2 + a^3 + ... + a^{(n-1)}
   \]

2. **Geometric Series**:
   This series is a geometric series, and its sum can be calculated using the formula:
   \[
   S_n = \frac{a^n - 1}{a - 1} \quad \text{(if } a \neq 1\text{)}
   \]
   If `a = 1`, the sum simplifies to `n` since each term is `1`.

3. **Modulo Operation**:
   Since the result needs to be computed modulo `m`, we need to ensure that we handle large numbers carefully, especially when calculating powers of `a`.

4. **Efficient Computation**:
   We can use modular exponentiation to compute `a^n % m` efficiently, and we need to handle the case where `a = 1` separately.

Here's the complete Python program that implements the above logic:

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

def main():
    import sys
    input = sys.stdin.read
    a, n, m = map(int, input().strip().split())
    
    if a == 1:
        # If a is 1, the total coins saved is simply n
        total_coins = n % m
    else:
        # Calculate a^n % m
        a_n_mod_m = modular_exponentiation(a, n, m)
        # Calculate the total coins using the geometric series formula
        total_coins = (a_n_mod_m - 1) * pow(a - 1, m - 2, m) % m  # Using Fermat's Little Theorem for modular inverse
    
    print(total_coins)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- **modular_exponentiation**: This function computes \( base^{exp} \mod mod \) using the method of exponentiation by squaring, which is efficient for large exponents.
- **main function**: Reads input values, checks if `a` is `1`, and computes the total coins using the geometric series formula for `a != 1`. It uses Fermat's Little Theorem to compute the modular inverse of `(a - 1)` when needed.
- Finally, it prints the total number of coins modulo `m`. 

This program efficiently handles the constraints provided and computes the result in a manner that avoids overflow and maintains performance.