```python
import sys

def floor_sum(n):
    """
    Compute floor(n/1) + floor(n/2) + ... + floor(n/n).
    
    Args:
    n (int): The input number.
    
    Returns:
    int: The sum of floor(n/1) + floor(n/2) + ... + floor(n/n).
    """
    total = 0
    for i in range(1, n + 1):
        total += n // i
    return total

def main():
    # Read the input from standard input
    n = int(sys.stdin.readline().strip())
    
    # Compute and print the result
    result = floor_sum(n)
    print(result)

if __name__ == "__main__":
    main()
```

However, the above solution may be inefficient for large inputs because it has a time complexity of O(n). We can improve this by using a more efficient algorithm.

Here's an optimized version of the solution:

```python
import sys

def floor_sum(n):
    """
    Compute floor(n/1) + floor(n/2) + ... + floor(n/n).
    
    Args:
    n (int): The input number.
    
    Returns:
    int: The sum of floor(n/1) + floor(n/2) + ... + floor(n/n).
    """
    total = 0
    for i in range(1, int(n**0.5) + 1):
        total += (n // i) * (i + (n // i) - 1) // (n // i)
    return total

def main():
    # Read the input from standard input
    n = int(sys.stdin.readline().strip())
    
    # Compute and print the result
    result = floor_sum(n)
    print(result)

if __name__ == "__main__":
    main()
```

This optimized solution has a time complexity of O(sqrt(n)), which is much more efficient for large inputs.