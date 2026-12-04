```python
import math

def count_pairs(n):
    """
    Count the number of ordered pairs (a, b) of positive integers that satisfy a * b <= n.
    
    Args:
    n (int): The maximum area of the rectangles.
    
    Returns:
    int: The number of pairs.
    """
    count = 0
    for a in range(1, int(math.sqrt(n)) + 1):
        # For each a, count the number of b's that satisfy a * b <= n
        count += n // a
    return count

# Read the input from standard input
n = int(input())

# Calculate and print the result
result = count_pairs(n)
print(result)
```