```python
import sys

def count_divisible_pairs(n, k, numbers):
    """
    Count the pairs of indices (i, j) with i < j such that ai · aj is divisible by k.

    Args:
        n (int): The number of integers.
        k (int): The divisor.
        numbers (list): A list of integers.

    Returns:
        int: The number of pairs of indices (i, j) with i < j such that ai · aj is divisible by k.
    """
    count = 0
    for i in range(n):
        for j in range(i + 1, n):
            # Check if the product of numbers[i] and numbers[j] is divisible by k
            if (numbers[i] * numbers[j]) % k == 0:
                count += 1
    return count

def main():
    # Read input from standard input
    n, k = map(int, sys.stdin.readline().split())
    numbers = list(map(int, sys.stdin.readline().split()))

    # Count the pairs of indices (i, j) with i < j such that ai · aj is divisible by k
    count = count_divisible_pairs(n, k, numbers)

    # Print the result to standard output
    print(count)

if __name__ == "__main__":
    main()
```