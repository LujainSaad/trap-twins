```python
import sys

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
        # For each a, count the number of b's that satisfy a * b <= n
        count += n // a
    return count

def main():
    # Read the input from standard input
    n = int(sys.stdin.readline().strip())
    
    # Count the number of pairs
    num_pairs = count_pairs(n)
    
    # Print the result to standard output
    print(num_pairs)

if __name__ == "__main__":
    main()
```