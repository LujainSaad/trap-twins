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

    # Calculate the sum using the formula for geometric series
    # (a^0 + a^1 + a^2 + ... + a^(n−1)) = (a^n - 1) / (a - 1)
    # We use the property of modular arithmetic that (a * b) % m = ((a % m) * (b % m)) % m
    # to avoid overflow
    sum_mod_m = ((pow(a, n, m) - 1) * pow(a - 1, -1, m)) % m

    return sum_mod_m


def main():
    # Read the input from standard input
    a, n, m = map(int, input().split())

    # Calculate and print the sum modulo m
    print(power_sum(a, n, m))


if __name__ == "__main__":
    main()
```