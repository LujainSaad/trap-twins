```python
def floor_sum(n):
    """
    Compute the sum of floor(n/1) + floor(n/2) + ... + floor(n/n).
    
    Args:
    n (int): The input number.
    
    Returns:
    int: The sum of floor divisions.
    """
    total = 0
    for i in range(1, n + 1):
        total += n // i
    return total

# Read the input from standard input
n = int(input())

# Compute and print the result
result = floor_sum(n)
print(result)
```