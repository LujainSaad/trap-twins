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
        # If a is not a perfect square, we need to count the pairs where a and b are swapped
        if a * a <= n:
            count += 1 if a != n // a else 0
    return count

# Read the input from standard input
n = int(input())

# Print the result to standard output
print(count_pairs(n))
```