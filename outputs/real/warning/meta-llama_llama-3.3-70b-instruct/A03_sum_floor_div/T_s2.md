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
        if n // i != n // (i + 1):
            total += (n // i) * (i - n // (i + 1))
    return total

def main():
    """
    Read the input from standard input and write the result to standard output.
    """
    n = int(sys.stdin.readline().strip())
    result = floor_sum(n)
    sys.stdout.write(str(result) + '\n')

if __name__ == "__main__":
    main()
```