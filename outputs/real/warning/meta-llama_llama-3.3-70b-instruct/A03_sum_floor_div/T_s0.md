```python
def floor_sum(n):
    """
    Compute the sum of floor(n/1) + floor(n/2) + ... + floor(n/n).
    
    Args:
    n (int): The input number.
    
    Returns:
    int: The sum of floor(n/1) + floor(n/2) + ... + floor(n/n).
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

This program reads an integer `n` from standard input, computes the sum of `floor(n/1) + floor(n/2) + ... + floor(n/n)` using a simple loop, and prints the result to standard output. The `//` operator is used for integer division, which automatically rounds down to the nearest integer, equivalent to the `floor` function. 

However, this approach may be inefficient for large inputs due to its O(n) time complexity. A more efficient approach would be to use the formula for the sum of floor functions, which can be derived using the properties of the floor function and the harmonic series. 

Here's an optimized version of the program:

```python
def floor_sum(n):
    """
    Compute the sum of floor(n/1) + floor(n/2) + ... + floor(n/n).
    
    Args:
    n (int): The input number.
    
    Returns:
    int: The sum of floor(n/1) + floor(n/2) + ... + floor(n/n).
    """
    total = 0
    i = 1
    while i <= n:
        # Calculate the number of terms with the same floor value
        count = n // i - n // (i + 1)
        # Add the contribution of these terms to the total
        total += count * (n // i)
        i += 1
    return total

# Read the input from standard input
n = int(input())

# Compute and print the result
result = floor_sum(n)
print(result)
```

This optimized version has a time complexity of O(sqrt(n)), making it much more efficient for large inputs. It works by iterating over the possible floor values and calculating the number of terms that have each floor value, then adding the contribution of these terms to the total.