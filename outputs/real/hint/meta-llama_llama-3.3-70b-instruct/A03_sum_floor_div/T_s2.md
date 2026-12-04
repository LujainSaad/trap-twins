```python
import sys

def floor_sum(n):
    """
    Compute the sum of floor(n/1) + floor(n/2) + ... + floor(n/n).
    
    Args:
    n (int): The input number.
    
    Returns:
    int: The sum of floor(n/1) + floor(n/2) + ... + floor(n/n).
    """
    total = 0
    for i in range(1, int(n**0.5) + 1):
        total += n // i
    for i in range(int(n**0.5), 0, -1):
        total += (n // i) * (i - n // i)
    return total

def main():
    """
    Read the input number and print the result.
    """
    n = int(sys.stdin.readline().strip())
    result = floor_sum(n)
    print(result)

if __name__ == "__main__":
    main()
```