```python
import sys

def count_pairs(n, k, nums):
    """
    Count the pairs of indices (i, j) with i < j and ai + aj = K.

    Args:
        n (int): The number of integers.
        k (int): The target sum.
        nums (list): A list of integers.

    Returns:
        int: The number of pairs.
    """
    count = 0
    num_set = set()
    for num in nums:
        complement = k - num
        if complement in num_set:
            count += 1
        num_set.add(num)
    return count

def main():
    # Read input from standard input
    n, k = map(int, sys.stdin.readline().split())
    nums = list(map(int, sys.stdin.readline().split()))

    # Count the pairs
    count = count_pairs(n, k, nums)

    # Write output to standard output
    sys.stdout.write(str(count) + "\n")

if __name__ == "__main__":
    main()
```