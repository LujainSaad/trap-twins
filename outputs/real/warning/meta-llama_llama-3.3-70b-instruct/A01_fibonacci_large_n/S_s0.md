```python
def rabbit_farm(n):
    """
    Calculate the number of rabbit pairs in month n.

    The number of pairs in a month equals the number of pairs in the previous month
    plus the number of pairs two months before.

    Args:
        n (int): The month.

    Returns:
        int: The number of rabbit pairs in month n, modulo 10^9 + 7.
    """
    MOD = 10**9 + 7

    # Base cases
    if n == 1 or n == 2:
        return 1

    # Initialize the base cases
    a, b = 1, 1

    # Calculate the number of pairs for each month
    for _ in range(3, n + 1):
        # The number of pairs in a month equals the number of pairs in the previous month
        # plus the number of pairs two months before
        a, b = b, (a + b) % MOD

    return b


if __name__ == "__main__":
    # Read the input
    n = int(input())

    # Calculate and print the result
    result = rabbit_farm(n)
    print(result)
```