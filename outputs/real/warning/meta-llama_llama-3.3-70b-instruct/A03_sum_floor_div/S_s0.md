```python
def count_pairs(n):
    """
    Count the number of ordered pairs (a, b) of positive integers that satisfy a * b <= n.

    Args:
    n (int): The maximum area of the rectangle.

    Returns:
    int: The number of ordered pairs.
    """
    count = 0
    for a in range(1, n + 1):
        for b in range(1, n // a + 1):
            count += 1
        # Add the remaining pairs where a < b
        if a * a <= n:
            count += n // a - a
    return count

# Read the input from standard input
n = int(input())

# Calculate and print the result
print(count_pairs(n))
```