To solve the problem of calculating the total number of coins Omar saves over `n` days, where he saves `1` coin on the first day and `a` times as many coins on each subsequent day, we can break down the problem as follows:

1. **Understanding the Coin Accumulation**:
   - On day 1, he saves `1` coin.
   - On day 2, he saves `a` coins.
   - On day 3, he saves `a^2` coins.
   - On day 4, he saves `a^3` coins.
   - ...
   - On day `n`, he saves `a^(n-1)` coins.

   The total number of coins saved after `n` days can be expressed as:
   \[
   \text{Total Coins} = 1 + a + a^2 + a^3 + ... + a^{(n-1)}
   \]

2. **Geometric Series**:
   The above expression is a geometric series. The sum of a geometric series can be calculated using the formula:
   \[
   S_n = \frac{1 - a^n}{1 - a} \quad \text{if } a \neq 1
   \]
   If `a = 1`, the total coins saved is simply `n` since he saves `1` coin every day.

3. **Modulo Operation**:
   Since the result can be very large, we need to compute the result modulo `m`.

4. **Efficient Calculation**:
   - We can use modular exponentiation to compute `a^n % m` efficiently.
   - We also need to handle the case where `a = 1` separately.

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
        a_n = modular_exponentiation(a, n, m)
        # Calculate the total coins using the geometric series formula
        total_coins = (a_n - 1) * pow(a - 1, m - 2, m) % m  # Using Fermat's Little Theorem for modular inverse
    
    print(total_coins)

if __name__ == "__main__":
    main()
```

### Explanation of the Code:
- **modular_exponentiation**: This function computes \( base^{exp} \mod mod \) using the method of exponentiation by squaring, which is efficient and works in \( O(\log(exp)) \) time.
- **main**: This function reads the input values, checks if `a` is `1`, and calculates the total coins using the geometric series formula. If `a` is not `1`, it computes \( a^n \) and uses Fermat's Little Theorem to find the modular inverse of \( a - 1 \) to compute the total coins modulo `m`.
- Finally, it prints the result. 

This program efficiently handles the constraints provided in the problem statement.