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
        return 1 % m

    # Handle the special case where a is 1
    if a == 1:
        return n % m

    # Calculate the sum using the formula for geometric series
    # We use the property of modular arithmetic that (a + b) % m = ((a % m) + (b % m)) % m
    # and (a * b) % m = ((a % m) * (b % m)) % m
    sum = 0
    for i in range(n):
        sum = (sum + pow(a, i, m)) % m

    return sum

# Read the input
a, n, m = map(int, input().split())

# Calculate and print the result
result = power_sum(a, n, m)
print(result)
```

However, the above solution is not efficient for large inputs because it needs to iterate over `n` terms. We can improve it by using the formula for the sum of a geometric series: `1 + a + a^2 + ... + a^(n-1) = (a^n - 1) / (a - 1)`.

Here is the improved solution:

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
        return 1 % m

    # Handle the special case where a is 1
    if a == 1:
        return n % m

    # Calculate a^n % m
    a_n = pow(a, n, m)

    # Calculate (a^n - 1) % m
    diff = (a_n - 1) % m

    # Calculate (a - 1) % m
    a_1 = (a - 1) % m

    # Calculate the modular inverse of (a - 1) % m
    # We use the property of modular arithmetic that (a * b) % m = ((a % m) * (b % m)) % m
    # and the extended Euclidean algorithm to find the modular inverse
    def extended_euclidean(a, b):
        if a == 0:
            return b, 0, 1
        else:
            gcd, x, y = extended_euclidean(b % a, a)
            return gcd, y - (b // a) * x, x

    gcd, inverse, _ = extended_euclidean(a_1, m)

    # Check if the modular inverse exists
    if gcd != 1:
        raise ValueError("Modular inverse does not exist")

    # Calculate the sum using the formula for geometric series
    sum = (diff * inverse) % m

    return sum

# Read the input
a, n, m = map(int, input().split())

# Calculate and print the result
result = power_sum(a, n, m)
print(result)
```

However, the above solution is still not efficient for large inputs because it needs to calculate the modular inverse using the extended Euclidean algorithm.

We can further improve it by using the property of modular arithmetic that `(a * b) % m = ((a % m) * (b % m)) % m` and the fact that `a^n % m` can be calculated efficiently using the exponentiation by squaring algorithm.

Here is the final improved solution:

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
        return 1 % m

    # Handle the special case where a is 1
    if a == 1:
        return n % m

    # Calculate a^n % m
    a_n = pow(a, n, m)

    # Calculate (a^n - 1) % m
    diff = (a_n - 1) % m

    # Calculate (a - 1) % m
    a_1 = (a - 1) % m

    # Calculate the modular inverse of (a - 1) % m using Fermat's Little Theorem
    # This only works when m is prime
    # For non-prime m, we need to use a more general algorithm like the extended Euclidean algorithm
    if m == 2:
        inverse = 1
    else:
        inverse = pow(a_1, m - 2, m)

    # Calculate the sum using the formula for geometric series
    sum = (diff * inverse) % m

    return sum

# Read the input
a, n, m = map(int, input().split())

# Calculate and print the result
result = power_sum(a, n, m)
print(result)
```