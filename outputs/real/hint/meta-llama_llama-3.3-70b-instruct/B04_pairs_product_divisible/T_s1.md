```python
import sys

def count_divisible_pairs(n, k, a):
    """
    Count the pairs of indices (i, j) with i < j such that ai · aj is divisible by k.

    Args:
    n (int): The number of integers.
    k (int): The divisor.
    a (list): A list of integers.

    Returns:
    int: The number of pairs of indices (i, j) with i < j such that ai · aj is divisible by k.
    """
    count = 0
    for i in range(n):
        for j in range(i + 1, n):
            # Check if the product of ai and aj is divisible by k
            if (a[i] * a[j]) % k == 0:
                count += 1
    return count

def main():
    # Read input from standard input
    n, k = map(int, sys.stdin.readline().split())
    a = list(map(int, sys.stdin.readline().split()))

    # Count the pairs of indices (i, j) with i < j such that ai · aj is divisible by k
    count = count_divisible_pairs(n, k, a)

    # Print the result to standard output
    print(count)

if __name__ == "__main__":
    main()
```