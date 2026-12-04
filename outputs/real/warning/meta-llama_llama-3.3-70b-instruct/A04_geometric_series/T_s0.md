```python
def power_sum(a, n, m):
    """
    Compute (a^0 + a^1 + a^2 + ... + a^(n−1)) modulo m.

    Args:
        a (int): The base number.
        n (int): The number of terms.
        m (int): The modulo.

    Returns:
        int: The sum modulo m.
    """
    # Handle the special case where a is 1
    if a == 1:
        return n % m

    # Initialize the result
    result = 0

    # Compute the sum using the formula for geometric series
    # We use the property of modular arithmetic that (a + b) % m = ((a % m) + (b % m)) % m
    # and (a * b) % m = ((a % m) * (b % m)) % m
    # to avoid overflow
    result = (pow(a, n, m) - 1) * pow(a - 1, -1, m) % m

    return result

# Read the input
a, n, m = map(int, input().split())

# Compute and print the result
print(power_sum(a, n, m))
```

This Python program reads three integers `a`, `n`, and `m` from standard input, computes the sum `(a^0 + a^1 + a^2 + ... + a^(n−1))` modulo `m`, and prints the result to standard output. It uses the formula for the sum of a geometric series and the properties of modular arithmetic to avoid overflow. The `pow` function is used with three arguments to compute the power modulo `m` efficiently. The `pow` function with three arguments uses the "Exponentiation by squaring" algorithm, which has a time complexity of O(log n).