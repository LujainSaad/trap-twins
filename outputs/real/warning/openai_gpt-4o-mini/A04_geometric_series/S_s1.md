To solve the problem of calculating the total number of coins Omar saves over `n` days, where he saves coins in a geometric progression, we can break down the problem as follows:

1. **Understanding the Coin Saving Pattern**:
   - On day 1, he saves `1` coin.
   - On day 2, he saves `a` coins.
   - On day 3, he saves `a^2` coins.
   - On day 4, he saves `a^3` coins.
   - This continues until day `n`, where he saves `a^(n-1)` coins.

   The total number of coins saved after `n` days can be expressed as:
   \[
   \text{Total Coins} = 1 + a + a^2 + a^3 + ... + a^{(n-1)}
   \]

   This is a geometric series, and the sum of a geometric series can be calculated using the formula:
   \[
   S_n = \frac{a^n - 1}{a - 1} \quad \text{(if } a \neq 1\text{)}
   \]
   If `a = 1`, the total is simply `n` since he saves `1` coin every day.

2. **Modulo Operation**:
   Since the result can be very large, we need to compute the result modulo `m`.

3. **Efficient Computation**:
   - For large values of `n`, directly computing powers of `a` can lead to inefficiencies. We can use modular exponentiation to compute powers efficiently.
   - We also need to handle the case where `a = 1` separately.

Here is the complete Python program that implements the above logic:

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

def total_coins(a, n, m):
    if a == 1:
        # If a is 1, the total coins are simply n
        return n % m
    else:
        # Calculate a^n % m
        a_n = modular_exponentiation(a, n, m)
        # Calculate the total coins using the geometric series formula
        # (a^n - 1) / (a - 1) mod m
        total = (a_n - 1 + m) % m  # a^n - 1
        denominator = (a - 1) % m
        
        # To divide by (a - 1) in modular arithmetic, we need the modular inverse
        # Using Fermat's Little Theorem to find the modular inverse
        denominator_inv = modular_exponentiation(denominator, m - 2, m)
        
        # Total coins modulo m
        total_coins = (total * denominator_inv) % m
        return total_coins

# Read input
import sys
input = sys.stdin.read
a, n, m = map(int, input().strip().split())

# Calculate and print the result
print(total_coins(a, n, m))
```

### Explanation of the Code:
- The `modular_exponentiation` function computes \( base^{exp} \mod mod \) efficiently using the method of exponentiation by squaring.
- The `total_coins` function computes the total number of coins saved using the geometric series formula, taking care of the modulo operations.
- The program reads input values for `a`, `n`, and `m`, then calculates and prints the total number of coins modulo `m`.