```python
import sys

def floor_sum(n):
    """
    Compute floor(n/1) + floor(n/2) + ... + floor(n/n).
    
    Args:
    n (int): The input number.
    
    Returns:
    int: The sum of floor divisions.
    """
    total = 0
    for i in range(1, int(n**0.5) + 1):
        total += n // i
    for i in range(int(n**0.5), 0, -1):
        if n // i != n // (i + 1):
            total += (i + 1) * (n // (i + 1)) - 1
    return total

def main():
    """
    Read an integer from standard input and print the result of floor_sum.
    """
    n = int(sys.stdin.readline().strip())
    print(floor_sum(n))

if __name__ == "__main__":
    main()
```