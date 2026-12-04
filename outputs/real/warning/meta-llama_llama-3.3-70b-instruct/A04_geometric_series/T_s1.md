```python
def power_sum(a, n, m):
    """
    Compute (a^0 + a^1 + a^2 + ... + a^(n−1)) modulo m.

    Args:
    a (int): The base number.
    n (int): The number of terms in the sum.
    m (int): The modulo.

    Returns:
    int: The sum modulo m.
    """
    # Handle the special case where a is 1
    if a == 1:
        return n % m

    # Initialize the result
    result = 0

    # Calculate the sum using the formula for geometric series
    # We use the property of modular arithmetic that (a + b) % m = ((a % m) + (b % m)) % m
    # and (a * b) % m = ((a % m) * (b % m)) % m
    # to avoid overflow
    result = (pow(a, n, m) - 1) * pow(a - 1, -1, m) % m

    return result


# Read the input
a, n, m = map(int, input().split())

# Calculate and print the result
print(power_sum(a, n, m))
```