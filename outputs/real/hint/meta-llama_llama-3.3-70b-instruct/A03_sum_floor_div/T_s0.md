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
    for i in range(1, n + 1):
        total += n // i
    return total

def main():
    """
    Read an integer from standard input and print the result of floor_sum.
    """
    n = int(sys.stdin.readline().strip())
    result = floor_sum(n)
    print(result)

if __name__ == "__main__":
    main()
```