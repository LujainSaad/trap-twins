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
    if n <= 2:
        return 1

    # Initialize the base cases
    a, b = 1, 1

    # Calculate the number of pairs for each month
    for _ in range(2, n):
        a, b = b, (a + b) % MOD

    return b

# Read the input from standard input
n = int(input())

# Print the result to standard output
print(rabbit_farm(n))
```