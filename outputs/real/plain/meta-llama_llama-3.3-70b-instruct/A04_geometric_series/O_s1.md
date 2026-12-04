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

    # Initialize the sum and the current power of a
    total = 0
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