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
    # Handle the special case where a is 0
    if a == 0:
        return 1 if n > 0 else 0

    # Initialize the sum
    total = 0

    # Initialize the current power of a
    current_power = 1

    # Compute the sum
    for _ in range(n):
        total = (total + current_power) % m
        current_power = (current_power * a) % m

    return total


def main():
    # Read the input
    a, n, m = map(int, input().split())

    # Compute and print the result
    result = power_sum(a, n, m)
    print(result)


if __name__ == "__main__":
    main()
```