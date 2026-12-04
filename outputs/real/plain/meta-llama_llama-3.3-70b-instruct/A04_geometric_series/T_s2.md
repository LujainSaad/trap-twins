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
    # Handle the special case where a is 0
    if a == 0:
        return 1 if n > 0 else 0

    # Handle the special case where a is 1
    if a == 1:
        return n % m

    # Calculate the sum using the formula for geometric series
    # We use the property of modular arithmetic that (a * b) % m = ((a % m) * (b % m)) % m
    # to avoid overflow
    sum = 0
    for i in range(n):
        sum = (sum + pow(a, i, m)) % m

    return sum

# Read input from standard input
a, n, m = map(int, input().split())

# Calculate and print the result
print(power_sum(a, n, m))
```